# Runs the study site on this computer only. Close the window to stop it.
$root = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot 'docs'))
$types = @{ '.html'='text/html; charset=utf-8'; '.js'='text/javascript; charset=utf-8'; '.css'='text/css; charset=utf-8'; '.json'='application/json'; '.webmanifest'='application/manifest+json'; '.pdf'='application/pdf'; '.png'='image/png'; '.jpg'='image/jpeg'; '.svg'='image/svg+xml'; '.ico'='image/x-icon'; '.woff2'='font/woff2'; '.wasm'='application/wasm' }
$server = $null
foreach ($port in 8766..8776) {
  $try = New-Object System.Net.HttpListener
  $try.Prefixes.Add("http://localhost:$port/")
  try { $try.Start(); $server = $try; break } catch { }
}
if (-not $server) { Write-Host 'Could not start. Ports 8766 to 8776 are all in use.'; exit 1 }
$url = "http://localhost:$port/"
Write-Host "Semora is running at $url"
Write-Host 'Keep this window open. Close it to stop.'
if (-not $env:SEMORA_NO_OPEN) { Start-Process $url }
while ($server.IsListening) {
  $c = $server.GetContext()
  $r = $c.Response
  try {
    # The only thing this server can write: the prepared Semora lessons, and only from this site's own page
    if ($c.Request.HttpMethod -eq 'POST') {
      $r.StatusCode = 403
      if ($c.Request.Url.AbsolutePath -cmatch '^/save/(lessons-(en|ta)\.json)$') {
        $name = $Matches[1]
        if ($c.Request.Headers['Origin'] -eq "http://localhost:$port" -and $c.Request.ContentLength64 -gt 2 -and $c.Request.ContentLength64 -lt 20MB) {
          $ms = New-Object IO.MemoryStream
          $c.Request.InputStream.CopyTo($ms)
          [IO.File]::WriteAllBytes((Join-Path $root $name), $ms.ToArray())
          $r.StatusCode = 200
        }
      }
      continue
    }
    $rel = [Uri]::UnescapeDataString($c.Request.Url.AbsolutePath).TrimStart('/')
    $file = [IO.Path]::GetFullPath((Join-Path $root $rel))
    if (Test-Path -LiteralPath $file -PathType Container) { $file = Join-Path $file 'index.html' }
    $inside = $file.StartsWith($root + [IO.Path]::DirectorySeparatorChar)
    if ($inside -and (Test-Path -LiteralPath $file -PathType Leaf)) {
      $type = $types[[IO.Path]::GetExtension($file).ToLower()]
      if (-not $type) { $type = 'application/octet-stream' }
      $r.ContentType = $type
      $r.Headers.Add('Cache-Control', 'no-cache')
      $b = [IO.File]::ReadAllBytes($file)
      $r.ContentLength64 = $b.Length
      if ($c.Request.HttpMethod -ne 'HEAD') { $r.OutputStream.Write($b, 0, $b.Length) }
    } else { $r.StatusCode = 404 }
  } catch { } finally { try { $r.Close() } catch { } }
}
