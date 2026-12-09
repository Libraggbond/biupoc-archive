---
title: 'vsftpd-backdoor: VSFTPD 2.3.4 - Backdoor Command Execution'
cve: ''
severity: 高危
type: ''
vendor: ''
product: VSFTPD
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/vsftpd-backdoor.yaml
biupoc_url: https://poc.biu.life/ti/KW37duWFWHVZukbRWC9xpE_x4H7Zs0XxqBA-fj9nvytWh-VSDTsck-yDC2ioyxKkkfLrEOsVAlskS5oYHElSqC_heYERiSbX23Vcy1s
references:
- https://nvd.nist.gov/vuln/detail/CVE-2011-2523
- https://www.exploit-db.com/exploits/49757
- https://www.rapid7.com/db/modules/exploit/unix/ftp/vsftpd_234_backdoor/
- https://nmap.org/nsedoc/scripts/ftp-vsftpd-backdoor.html
- https://www.exploit-db.com/exploits/17491
- https://packetstormsecurity.com/files/102745/VSFTPD-2.3.4-Backdoor-Command-Execution.html
- https://github.com/Lynk4/CVE-2011-2523
- https://vigilance.fr/vulnerability/vsftpd-backdoor-in-version-2-3-4-10805
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=33416
- https://metalkey.github.io/vsftpd-v234-backdoor-command-execution.html
---

# vsftpd-backdoor: VSFTPD 2.3.4 - Backdoor Command Execution

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KW37duWFWHVZukbRWC9xpE_x4H7Zs0XxqBA-fj9nvytWh-VSDTsck-yDC2ioyxKkkfLrEOsVAlskS5oYHElSqC_heYERiSbX23Vcy1s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：VSFTPD
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

VSFTPD 2.3.4 contains a backdoor command execution vulnerability.fofa: app="vsftpd"

## PoC

```yaml
id: vsftpd-backdoor

info:
  name: VSFTPD 2.3.4 - Backdoor Command Execution
  author: pussycat0x
  severity: critical
  description: |
    VSFTPD 2.3.4 contains a backdoor command execution vulnerability.
    fofa: app="vsftpd"
  reference:
    - https://www.rapid7.com/db/modules/exploit/unix/ftp/vsftpd_234_backdoor/
  tags: network,vsftpd,ftp,backdoor

set:
  hostname: request.url.host
  host: request.url.domain
rules:
  r0:
    request:
      type: tcp
      host: "{{hostname}}"
      data: "USER anonymous\r\nPASS anonymous\r\n"
    expression: response.raw.bcontains(b'vsFTPd 2.3.4')
  r1:
    request:
      type: tcp
      host: "{{host}}:21"
      data: "USER anonymous\r\nPASS anonymous\r\n"
    expression: response.raw.bcontains(b'vsFTPd 2.3.4')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_vsftpd-backdoor-vsftpd-2-3-4-backdoor-command-execution.yaml`](../../pocs/2025/2025_vsftpd-backdoor-vsftpd-2-3-4-backdoor-command-execution.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/vsftpd-backdoor.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2011-2523
- https://www.exploit-db.com/exploits/49757
- https://www.rapid7.com/db/modules/exploit/unix/ftp/vsftpd_234_backdoor/
- https://nmap.org/nsedoc/scripts/ftp-vsftpd-backdoor.html
- https://www.exploit-db.com/exploits/17491
- https://packetstormsecurity.com/files/102745/VSFTPD-2.3.4-Backdoor-Command-Execution.html
- https://github.com/Lynk4/CVE-2011-2523
- https://vigilance.fr/vulnerability/vsftpd-backdoor-in-version-2-3-4-10805
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=33416
- https://metalkey.github.io/vsftpd-v234-backdoor-command-execution.html
