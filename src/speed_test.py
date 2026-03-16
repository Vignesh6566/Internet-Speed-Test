# Speed test logic is entirely client-side (JavaScript).
# The browser measures real throughput against Cloudflare CDN endpoints:
#   Download: https://speed.cloudflare.com/__down?bytes=<size>
#   Upload:   https://speed.cloudflare.com/__up
#   Ping:     https://speed.cloudflare.com/__down?bytes=0
# No server-side Python logic is needed for measurement.
