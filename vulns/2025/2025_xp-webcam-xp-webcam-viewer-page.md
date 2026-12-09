---
title: 'xp-webcam: XP Webcam Viewer Page'
cve: ''
severity: 中危
type: ''
vendor: ''
product: xp webcam
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/xp-webcam.yaml
biupoc_url: https://poc.biu.life/ti/UdXS2QpUVS1prdWq0LVB62HJcDaxO_OzCKYm_-XlJvJM15ajOx5z36kOwZ2KFkDwDlcsrQ
references:
- https://s4e.io/tools/xp-webcam-viewer-page-scanner
- https://www.webcamxp.com/
- http://www.insecam.org/en/bytype/webcamxp
- https://c.51pwn.com/51pwn/
- https://wiki.instar.com/en/Software/Windows/WebCam_XP/
- https://webcamxp.en.uptodown.com/windows
- https://camlytics.com/camera/webcamxp
- http://109.233.191.130:8080/
- https://apkpure.com/viewer-for-webcamxp-ip-cameras/ipcamviewer.app.for_webcamxp
- https://nuclei-templates.com/vulnerability/dast/
---

# xp-webcam: XP Webcam Viewer Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UdXS2QpUVS1prdWq0LVB62HJcDaxO_OzCKYm_-XlJvJM15ajOx5z36kOwZ2KFkDwDlcsrQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：xp webcam
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Searches for exposed webcams by querying the /mobile.html endpoint and the existence of webcamXP in the body.

## PoC

```yaml
id: xp-webcam

info:
  name: XP Webcam Viewer Page
  author: aashiq
  severity: medium
  description: Searches for exposed webcams by querying the /mobile.html endpoint and the existence of webcamXP in the body.
  metadata:
    max-request: 1
  tags: webcam,iot,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/mobile.html"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "webcams and ip cameras server for windows"
        part: body

      - type: word
        words:
          - "Please provide a valid username/password to access this server."
        part: body
        negative: true
# digest: 4b0a00483046022100b63060ffa0f72a027512463922c81602b296a08227bab9496f9bcfe732fb30a4022100976adfe50b8c31e4c3af3890ef22acc4e7ea7e917e0c0c1238ec729313ebbf55:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_xp-webcam-xp-webcam-viewer-page.yaml`](../../pocs/2025/2025_xp-webcam-xp-webcam-viewer-page.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/xp-webcam.yaml
- https://s4e.io/tools/xp-webcam-viewer-page-scanner
- https://www.webcamxp.com/
- http://www.insecam.org/en/bytype/webcamxp
- https://c.51pwn.com/51pwn/
- https://wiki.instar.com/en/Software/Windows/WebCam_XP/
- https://webcamxp.en.uptodown.com/windows
- https://camlytics.com/camera/webcamxp
- http://109.233.191.130:8080/
- https://apkpure.com/viewer-for-webcamxp-ip-cameras/ipcamviewer.app.for_webcamxp
- https://nuclei-templates.com/vulnerability/dast/
