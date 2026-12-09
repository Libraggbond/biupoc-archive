---
title: 'rsyncd-detect: Rsyncd Service - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Rsyncd Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/rsyncd-detect.yaml
biupoc_url: https://poc.biu.life/ti/uiU_i8884KcP_q-GuRxMqnNUHauhuO9ggTNGTzVW07-a5LParqSAQ06xWxltXvgERZL362h0xw
references:
- https://github.com/ping-0day/templates/blob/main/detect-rsyncd.yaml
- https://www.man7.org/linux/man-pages/man5/rsyncd.conf.5.html
- https://stackoverflow.com/questions/27056829/how-do-i-check-if-the-rsyncd-server-is-alive
- https://superuser.com/questions/1508764/how-to-verify-rsync-daemon-on-a-remote-server-is-accepting-connections
- https://linux.die.net/man/5/rsyncd.conf
- https://hackviser.com/tactics/pentesting/services/rsync
- https://oneuptime.com/blog/post/2026-03-02-how-to-set-up-rsyncd-for-remote-synchronization-on-ubuntu/view
- https://www.atlantic.net/vps-hosting/how-to-setup-rsync-daemon-linux-server/
---

# rsyncd-detect: Rsyncd Service - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uiU_i8884KcP_q-GuRxMqnNUHauhuO9ggTNGTzVW07-a5LParqSAQ06xWxltXvgERZL362h0xw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Rsyncd Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Rsyncd service was detected.

## PoC

```yaml
id: rsyncd-detect

info:
  name: Rsyncd Service - Detect
  author: vsh00t,geeknik
  severity: info
  verified: true
  description: |-
    Rsyncd service was detected.
  reference:
    - https://linux.die.net/man/1/rsync
  tags: network,rsyncd
  created: 2023/02/06

set:
  hostname: request.url.host
  host: request.url.domain
rules:
  r0:
    request:
      type: tcp
      host: "{{hostname}}"
      data: "?\r\n"
    expression: 'response.raw.bcontains(b"RSYNCD:")'
  r1:
    request:
      type: tcp
      host: "{{host}}:873"
      data: "?\r\n"
    expression: 'response.raw.bcontains(b"RSYNCD:")'
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_rsyncd-detect-rsyncd-service-detect.yaml`](../../pocs/2025/2025_rsyncd-detect-rsyncd-service-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/rsyncd-detect.yaml
- https://github.com/ping-0day/templates/blob/main/detect-rsyncd.yaml
- https://www.man7.org/linux/man-pages/man5/rsyncd.conf.5.html
- https://stackoverflow.com/questions/27056829/how-do-i-check-if-the-rsyncd-server-is-alive
- https://superuser.com/questions/1508764/how-to-verify-rsync-daemon-on-a-remote-server-is-accepting-connections
- https://linux.die.net/man/5/rsyncd.conf
- https://hackviser.com/tactics/pentesting/services/rsync
- https://oneuptime.com/blog/post/2026-03-02-how-to-set-up-rsyncd-for-remote-synchronization-on-ubuntu/view
- https://www.atlantic.net/vps-hosting/how-to-setup-rsync-daemon-linux-server/
