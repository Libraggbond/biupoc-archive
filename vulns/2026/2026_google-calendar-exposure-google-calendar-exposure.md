---
title: 'google-calendar-exposure: Google Calendar - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Google Calendar
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/google-calendar-exposure.yaml
biupoc_url: https://poc.biu.life/ti/i77eF5j_SeQGfS_knpGt11JiMiiabqB-GlweAqfRpKK7fmXfiTgLAFFf1TsTx1_nmcdkxdiKEUJqsMh8jTM
references:
- https://pentest-tools.com/vulnerabilities-exploits/google-calendar-exposure_28610
- https://www.netskope.com/blog/leaky-calendars-accidental-exposure-in-google-calendar
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20946022116
- https://securityaffairs.com/91393/digital-id/google-calendar-data-leak.html
- https://threatpost.com/google-calendar-settings-gaffes-exposes-users-meetings-company-details/148384/
- https://github.com/mxrch/GHunt/issues/95
- https://www.cloaked.com/post/is-your-google-calendar-putting-your-data-at-risk-what-you-need-to-know-about-the-recent-security-bug
- https://www.malwarebytes.com/blog/news/2026/01/malicious-google-calendar-invites-could-expose-private-data
---

# google-calendar-exposure: Google Calendar - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i77eF5j_SeQGfS_knpGt11JiMiiabqB-GlweAqfRpKK7fmXfiTgLAFFf1TsTx1_nmcdkxdiKEUJqsMh8jTM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Google Calendar
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected publicly accessible Google Calendar embedded on the target that may expose sensitive information including meeting details, attendee names, event schedules, and internal organizational data.

## PoC

```yaml
id: google-calendar-exposure

info:
  name: Google Calendar - Exposure
  author: DhiyaneshDk
  severity: low
  description: |
    Detected publicly accessible Google Calendar embedded on the target that may expose sensitive information including meeting details, attendee names, event schedules, and internal organizational data.
  reference:
    - https://support.google.com/calendar/answer/37083
  metadata:
    verified: true
    max-request: 1
  tags: google,calendar,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "calendar.google.com/calendar/embed"
          - "calendar.google.com/calendar/ical"
          - "calendar.google.com/calendar/u/0/embed"
          - "www.googleapis.com/calendar"
        condition: or

      - type: status
        status:
          - 200

      - type: word
        part: body
        words:
          - "reviewable_default_visibility"
        negative: true

    extractors:
      - type: regex
        name: calendar-url
        part: body
        regex:
          - "(https?://calendar\\.google\\.com/calendar/(?:embed|ical|u/0/embed)[^\"'\\s>]+)"
# digest: 4a0a00473045022100839e4fdd25ef6ee8b552d1dbf1c1767daada5ac0adab423fd8653b3ce21ca7a502205ac1b3abd38124b9ca659a42d2faf31ef79b79f1b1a77b59531692b7985d3351:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_google-calendar-exposure-google-calendar-exposure.yaml`](../../pocs/2026/2026_google-calendar-exposure-google-calendar-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/google-calendar-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/google-calendar-exposure_28610
- https://www.netskope.com/blog/leaky-calendars-accidental-exposure-in-google-calendar
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20946022116
- https://securityaffairs.com/91393/digital-id/google-calendar-data-leak.html
- https://threatpost.com/google-calendar-settings-gaffes-exposes-users-meetings-company-details/148384/
- https://github.com/mxrch/GHunt/issues/95
- https://www.cloaked.com/post/is-your-google-calendar-putting-your-data-at-risk-what-you-need-to-know-about-the-recent-security-bug
- https://www.malwarebytes.com/blog/news/2026/01/malicious-google-calendar-invites-could-expose-private-data
