---
title: 'ssh-weak-mac-algo: SSH Weak MAC Algorithms Enabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: SSH
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/ssh/ssh-weak-mac-algo.yaml
biupoc_url: https://poc.biu.life/ti/7kyRnRgx_wW3btXh9T9VzvB4ovir0DOIxpe5ao4LxgMOkfwuH11PO3GdRJqUCK3MYfLb11OlSr5ZR04OBSiS7TXzEduKEDg
references:
- https://www.virtuesecurity.com/kb/ssh-weak-mac-algorithms-enabled/
- https://www.tenable.com/plugins/nessus/71049
- https://unix.stackexchange.com/questions/760158/weak-mac-algorithms-supported-ssh
- https://community.cisco.com/t5/switching/cisco-ws-c3650-24ts-ssh-weak-mac-algorithms-enabled/td-p/5013053
- https://success.trendmicro.com/en-US/solution/KA-0008558
- https://www.microfocus.com/documentation/access-manager/5.0/security-guide/t45l3vkp79bz.html
- https://help.defense.com/en/articles/7947062-ssh-weak-mac-algorithms-enabled-linux-vulnerability
- https://www.dell.com/community/en/conversations/networking-general/ssh-weak-message-authentication-code-algorithms-n3248pxe-on/65030fa181761d01c0d99948
- https://www.moxa.com/en/support/product-support/security-advisory/mpsa-257314-security-enhancement-ssh-weak-mac-algorithms-enabled
- https://knowledge.broadcom.com/external/article/254765/ssh-weak-mac-algorithms-enabled.html
---

# ssh-weak-mac-algo: SSH Weak MAC Algorithms Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7kyRnRgx_wW3btXh9T9VzvB4ovir0DOIxpe5ao4LxgMOkfwuH11PO3GdRJqUCK3MYfLb11OlSr5ZR04OBSiS7TXzEduKEDg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：SSH
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The system's SSH configuration poses a security risk by allowing weak Message Authentication Code (MAC) algorithms, potentially exposing it to vulnerabilities and unauthorized access. It is crucial to update and strengthen the MAC algorithms for enhanced security.

## PoC

```yaml
id: ssh-weak-mac-algo

info:
  name: SSH Weak MAC Algorithms Enabled
  author: pussycat0x
  severity: low
  description: |
    The system's SSH configuration poses a security risk by allowing weak Message Authentication Code (MAC) algorithms, potentially exposing it to vulnerabilities and unauthorized access. It is crucial to update and strengthen the MAC algorithms for enhanced security.
  reference:
    - https://www.tenable.com/plugins/nessus/71049
  metadata:
    verified: true
    max-request: 2
    shodan-query: product:"OpenSSH"
  tags: js,enum,ssh,misconfig,network,vuln

javascript:
  - pre-condition: |
      isPortOpen(Host,Port);
    code: |
      let m = require("nuclei/ssh");
      let c = m.SSHClient();
      let response = c.ConnectSSHInfoMode(Host, Port);
      Export(response);
    args:
      Host: "{{Host}}"
      Port: "22"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "server_to_client_macs"
          - "client_to_server_macs"
        condition: and

      - type: word
        words:
          - "hmac-md5"
          - "hmac-md5-96"
          - "hmac-sha1-96"
          - "hmac-md5"
          - "hmac-md5-96"
          - "hmac-sha1-96"
        condition: or
# digest: 490a00463044022072eb125dda208274d62dfdc67c6f432bb316e90ad168bfe8ebff4e08dd510079022044278e8d49df4e4dae6038b599da14aaa279dae789c9a64ad6cc6112ffcab451:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ssh-weak-mac-algo-ssh-weak-mac-algorithms-enabled.yaml`](../../pocs/2025/2025_ssh-weak-mac-algo-ssh-weak-mac-algorithms-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/ssh/ssh-weak-mac-algo.yaml
- https://www.virtuesecurity.com/kb/ssh-weak-mac-algorithms-enabled/
- https://www.tenable.com/plugins/nessus/71049
- https://unix.stackexchange.com/questions/760158/weak-mac-algorithms-supported-ssh
- https://community.cisco.com/t5/switching/cisco-ws-c3650-24ts-ssh-weak-mac-algorithms-enabled/td-p/5013053
- https://success.trendmicro.com/en-US/solution/KA-0008558
- https://www.microfocus.com/documentation/access-manager/5.0/security-guide/t45l3vkp79bz.html
- https://help.defense.com/en/articles/7947062-ssh-weak-mac-algorithms-enabled-linux-vulnerability
- https://www.dell.com/community/en/conversations/networking-general/ssh-weak-message-authentication-code-algorithms-n3248pxe-on/65030fa181761d01c0d99948
- https://www.moxa.com/en/support/product-support/security-advisory/mpsa-257314-security-enhancement-ssh-weak-mac-algorithms-enabled
- https://knowledge.broadcom.com/external/article/254765/ssh-weak-mac-algorithms-enabled.html
