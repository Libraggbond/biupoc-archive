---
title: 'ftp-service-running: FTP Service Running'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ftp service running
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/ftp-service-running.yaml
biupoc_url: https://poc.biu.life/ti/dQTkW-aqaCzHqHp-0L0mFVXdNI4QpOpwX-TZohPKikJ9HbUuJcSZziJJ65OuxBeZP1e1VXkfPQ
references:
- https://serverfault.com/questions/162406/how-can-i-determine-which-ftp-server-is-running-on-my-ubuntu-box
- https://superuser.com/questions/661122/is-there-any-way-i-can-check-if-ftp-server-is-running-on-a-particular-server
- https://community.hpe.com/t5/operating-system-hp-ux/how-to-verify-ftp-service-is-running-from-remote/td-p/2838950
- https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ftp-status
- https://unix.stackexchange.com/questions/279383/how-to-check-if-ftp-is-installed-in-a-linux-server
- https://docs.tibco.com/pub/mftcc/8.4.4/doc/html/quick-start-guide/configure-start-ftp-service.htm
- https://www.linuxquestions.org/questions/linux-software-2/how-do-i-start-ftp-service-and-check-if-port-open-386065/
- https://www.tencentcloud.com/document/product/213/10912
- https://forums.fedoraforum.org/showthread.php?245282-What-FTP-service-is-running
- https://docs.oracle.com/cd/E23823_01/html/816-4555/wuftp-189.html
- https://www.acunetix.com/blog/articles/protecting-ftp-web-server/
- https://stackoverflow.com/questions/22437164/check-if-ftp-service-is-running
- https://medium.com/@im4818one/how-to-fix-the-ftp-service-in-windows-172c41422689
---

# ftp-service-running: FTP Service Running

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dQTkW-aqaCzHqHp-0L0mFVXdNI4QpOpwX-TZohPKikJ9HbUuJcSZziJJ65OuxBeZP1e1VXkfPQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ftp service running
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the FTP service is running.

## PoC

```yaml
id: ftp-service-running

info:
  name: FTP Service Running
  author: princechaddha
  severity: high
  description: Checks if the FTP service is running.
  impact: |
    FTP transmits data in plaintext, which can lead to unauthorized access and interception of credentials.
  remediation: |
    Disable the FTP service and use secure alternatives like SFTP.
  tags: windows,ftp,service,insecure,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell
      - powershell.exe
    args:
      - -ExecutionPolicy
      - Bypass
    pattern: "*.ps1"
    source: |
      Get-Service -Name ftpsvc | Select-Object -ExpandProperty Status

    matchers:
      - type: word
        words:
          - "Running"
# digest: 490a0046304402204a8d8cc533a8e430cb38130eab7ca3e802e62cc4dcca44aefd6d8cb3098fd4ac02202f372bfc8759a49ac3b8d4dd8f188d1389fcc9898cb92de65ffb8bfc36138e8c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ftp-service-running-ftp-service-running.yaml`](../../pocs/2025/2025_ftp-service-running-ftp-service-running.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/ftp-service-running.yaml
- https://serverfault.com/questions/162406/how-can-i-determine-which-ftp-server-is-running-on-my-ubuntu-box
- https://superuser.com/questions/661122/is-there-any-way-i-can-check-if-ftp-server-is-running-on-a-particular-server
- https://community.hpe.com/t5/operating-system-hp-ux/how-to-verify-ftp-service-is-running-from-remote/td-p/2838950
- https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ftp-status
- https://unix.stackexchange.com/questions/279383/how-to-check-if-ftp-is-installed-in-a-linux-server
- https://docs.tibco.com/pub/mftcc/8.4.4/doc/html/quick-start-guide/configure-start-ftp-service.htm
- https://www.linuxquestions.org/questions/linux-software-2/how-do-i-start-ftp-service-and-check-if-port-open-386065/
- https://www.tencentcloud.com/document/product/213/10912
- https://forums.fedoraforum.org/showthread.php?245282-What-FTP-service-is-running
- https://docs.oracle.com/cd/E23823_01/html/816-4555/wuftp-189.html
- https://www.acunetix.com/blog/articles/protecting-ftp-web-server/
- https://stackoverflow.com/questions/22437164/check-if-ftp-service-is-running
- https://medium.com/@im4818one/how-to-fix-the-ftp-service-in-windows-172c41422689
