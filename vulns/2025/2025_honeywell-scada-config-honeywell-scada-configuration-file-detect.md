---
title: 'honeywell-scada-config: Honeywell Scada Configuration File - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Honeywell Scada
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/honeywell-scada-config.yaml
biupoc_url: https://poc.biu.life/ti/b_AgbzdsXMfpjWnka3VGkcJzsr0idwfLK9c79JcBjjDe023nXqz2rmKC9aurr4dq8n3wGEUgwm5R7wfPcNk7EVpEDz2YqJUWS-Z5N3oJNg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/honeywell-scada-config.yaml
- https://www.scribd.com/document/750003702/nykaa
---

# honeywell-scada-config: Honeywell Scada Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b_AgbzdsXMfpjWnka3VGkcJzsr0idwfLK9c79JcBjjDe023nXqz2rmKC9aurr4dq8n3wGEUgwm5R7wfPcNk7EVpEDz2YqJUWS-Z5N3oJNg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Honeywell Scada
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Honeywell Scada configuration file was detected. The downloaded file opens with the file name and contains critical information about the destination address.

## PoC

```yaml
id: honeywell-scada-config

info:
  name: Honeywell Scada Configuration File - Detect
  author: alperenkesk
  severity: low
  description: Honeywell Scada configuration file was detected. The downloaded file opens with the file name and contains critical information about the destination address.
  reference:
    - https://www.exploit-db.com/exploits/44734
  metadata:
    max-request: 1
  tags: scada,config,exposure,edb,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/web_caps/webCapsConfig"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "DeviceSubClass"
          - "IPAddress"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502210083088bb4485ad518203212f5a503a17db4787ed1fdaac26ea26b2a92615adfb502203d897eef87c6452148040e60b47f90cc1a27356ab175ff63ee0ba142866ca387:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_honeywell-scada-config-honeywell-scada-configuration-file-detect.yaml`](../../pocs/2025/2025_honeywell-scada-config-honeywell-scada-configuration-file-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/honeywell-scada-config.yaml
- https://www.scribd.com/document/750003702/nykaa
