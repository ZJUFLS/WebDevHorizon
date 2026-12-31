When an uploaded asset is downloaded, only safe raster image formats should be served inline with their stored content type; every other asset should be forced to download as an attachment typed as `application/octet-stream`. In all cases, serve the response with MIME sniffing disabled so the browser never reinterprets the content type.

SVG files should no longer be accepted as image uploads. Reject them both in the upload client and on the server.
