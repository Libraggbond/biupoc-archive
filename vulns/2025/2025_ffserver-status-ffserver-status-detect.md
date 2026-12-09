---
title: 'ffserver-status: FFserver Status Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: FFserver
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/ffserver-status.yaml
biupoc_url: https://poc.biu.life/ti/WsKhVidl4DpabayNrzI-wllfGQOEvP6QfNCKFHHEDmGhmnpkrLFqRwJy8A8OZfosQ5O2d68E1Q
references:
- https://github.com/ping-0day/templates/blob/main/ffserver-detect.yaml
- https://s4e.io/tools/ffserver-exposure-scanner
- https://trac.ffmpeg.org/wiki/ffserver
- https://linux.die.net/man/1/ffserver
- https://www.alkannoide.com/2013/07/04/play-with-ffserver-a-quick-overview/
- https://linux.goeszen.com/ffserver-guide.html
- https://ffmpeg.org/pipermail/ffmpeg-devel/2008-June/049752.html
- https://manpages.ubuntu.com/manpages/bionic/man1/ffserver.1.html
---

# ffserver-status: FFserver Status Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WsKhVidl4DpabayNrzI-wllfGQOEvP6QfNCKFHHEDmGhmnpkrLFqRwJy8A8OZfosQ5O2d68E1Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：FFserver
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

FFserver status panel exposed.

## PoC

```yaml
id: ffserver-status

info:
  name: FFserver Status Detect
  author: notnotnotveg,tess
  severity: low
  description: FFserver status panel exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"ffserver Status"
  tags: exposure,exposures,logs,ffserver,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "ffserver Status"
          - "Available Streams"
          - "Connection Status"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100ecdc5b8fe6d11cd1c4c5c37cde22faf861a026b9819b3a946afd9d572166aba4022100cc27405fbdd93f9886180215760124a6f80ab966250f86a329a03942ff0d455d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ffserver-status-ffserver-status-detect.yaml`](../../pocs/2025/2025_ffserver-status-ffserver-status-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/ffserver-status.yaml
- https://github.com/ping-0day/templates/blob/main/ffserver-detect.yaml
- https://s4e.io/tools/ffserver-exposure-scanner
- https://trac.ffmpeg.org/wiki/ffserver
- https://linux.die.net/man/1/ffserver
- https://www.alkannoide.com/2013/07/04/play-with-ffserver-a-quick-overview/
- https://linux.goeszen.com/ffserver-guide.html
- https://ffmpeg.org/pipermail/ffmpeg-devel/2008-June/049752.html
- https://manpages.ubuntu.com/manpages/bionic/man1/ffserver.1.html
