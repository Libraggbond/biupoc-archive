---
title: 'node-integration-enabled: Electron Applications - Cross-Site Scripting & Remote Code Execution'
cve: ''
severity: 高危
type: ''
vendor: ''
product: node-integration-enabled Electron Applications
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/electron/node-integration-enabled.yaml
biupoc_url: https://poc.biu.life/ti/AG57_Y_xmFiA4AQy5oR7pBh4G6oGZQjHOBPK8fV9jqteuLvP4V2KjMPurH08CYlKWcZOSCg5kKmgW7ANQFIlQlSwHlQouqT4WpbHUeNsQaMfNyazueS3siyj-jeNYcb_47PwSK_wSNG3yA
references:
- https://sghosh2402.medium.com/cve-2020-16608-8cdad9f4d9b4
- https://thehackernews.com/2018/05/electron-node-integration.html
- https://www.levelblue.com/blogs/spiderlabs-blog/cve-2018-1000136-electron-nodeintegration-bypass
- https://infosecwriteups.com/remote-code-execution-through-cross-site-scripting-in-electron-f3b891ad637
- https://blog.doyensec.com/2017/08/03/electron-framework-security.html
- https://www.certik.com/blog/vulnerability-electron-based-application-malicious-code-execution
- https://electronjs.org/docs/latest/tutorial/security
- https://blog.electrovolt.io/posts/element-rce/
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/electron-desktop-apps/index.html
- https://gubello.me/blog/logseq-rce-via-pdf/
- https://blog.securelayer7.net/electron-app-security-risks/
- https://spaceraccoon.dev/open-sesame-escalating-open-redirect-to-rce-with-electron-code-review/
---

# node-integration-enabled: Electron Applications - Cross-Site Scripting & Remote Code Execution

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AG57_Y_xmFiA4AQy5oR7pBh4G6oGZQjHOBPK8fV9jqteuLvP4V2KjMPurH08CYlKWcZOSCg5kKmgW7ANQFIlQlSwHlQouqT4WpbHUeNsQaMfNyazueS3siyj-jeNYcb_47PwSK_wSNG3yA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：node-integration-enabled Electron Applications
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Electron Applications is susceptible to remote code execution by way of cross-site scripting via nodeIntegration by calling require('child_process').exec('COMMAND');.

## PoC

```yaml
id: node-integration-enabled

info:
  name: Electron Applications - Cross-Site Scripting & Remote Code Execution
  author: me9187
  severity: critical
  description: |
    Electron Applications is susceptible to remote code execution by way of cross-site scripting via nodeIntegration  by calling require('child_process').exec('COMMAND');.
  reference:
    - https://blog.yeswehack.com/yeswerhackers/exploitation/pentesting-electron-applications/
    - https://book.hacktricks.wiki/en/network-services-pentesting/pentesting-web/electron-desktop-apps/index.html#rce-xss--nodeintegration
  tags: electron,file,nodejs,xss

file:
  - extensions:
      - all
    matchers:
      - type: word
        words:
          - "nodeIntegration: true"
# digest: 4a0a00473045022074f2ab6fd9101377f1652a7f843122204eb287fde08fb7e1a0e40290b921801f022100f8150b68cef266ec7a07d754c2576a781e96e27b42aa78b6984898a621848276:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_node-integration-enabled-electron-applications-cross-site-scripting-remote-code-execution.yaml`](../../pocs/2025/2025_node-integration-enabled-electron-applications-cross-site-scripting-remote-code-execution.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/electron/node-integration-enabled.yaml
- https://sghosh2402.medium.com/cve-2020-16608-8cdad9f4d9b4
- https://thehackernews.com/2018/05/electron-node-integration.html
- https://www.levelblue.com/blogs/spiderlabs-blog/cve-2018-1000136-electron-nodeintegration-bypass
- https://infosecwriteups.com/remote-code-execution-through-cross-site-scripting-in-electron-f3b891ad637
- https://blog.doyensec.com/2017/08/03/electron-framework-security.html
- https://www.certik.com/blog/vulnerability-electron-based-application-malicious-code-execution
- https://electronjs.org/docs/latest/tutorial/security
- https://blog.electrovolt.io/posts/element-rce/
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/electron-desktop-apps/index.html
- https://gubello.me/blog/logseq-rce-via-pdf/
- https://blog.securelayer7.net/electron-app-security-risks/
- https://spaceraccoon.dev/open-sesame-escalating-open-redirect-to-rce-with-electron-code-review/
