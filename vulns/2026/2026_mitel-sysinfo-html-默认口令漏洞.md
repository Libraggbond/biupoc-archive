---
title: Mitel /sysinfo.html 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: Mitel
published: '2026-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_x4LR94wTNm1hQ-UIZD5_fWf8bnXoKkp6fzQ33DZStCjsi4aKCs_bCuSnyoeS6EqYzpzjuN8Qsaf40y203PjfRQ
references:
- https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-23-0006
- https://baldur.dk/blog/embedded-mitel-exploitation.html
- https://productdocuments.mitel.com/AEM/Applications/Contact%20Center/MiCC-B/9.3%20SP5/SIP/HTML5/content/admin-install/changing_the_default_administrator_password.html
- https://www.pbxmechanic.com/default-passwords-pbx.html
- https://pbxbook.com/other/mitel/sx200pass.html
- https://mitelforums.com/forum/index.php?topic=4710.0
- https://www.mitel.com/sites/default/files/s3_imports/Business%20Phone%20Systems/MiVoice%205000/Technical%20Documentation/8.1/EN/00_MiVoice%205000%20Manager%20-%20Installation%20and%20Configuration.pdf
---

# Mitel /sysinfo.html 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_x4LR94wTNm1hQ-UIZD5_fWf8bnXoKkp6fzQ33DZStCjsi4aKCs_bCuSnyoeS6EqYzpzjuN8Qsaf40y203PjfRQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Mitel
- **收录日期**：2026-05-15
- **PoC 状态**：Not yet public

## 描述

Mitel（前身为Aastra）是一家全球领先的企业通信解决方案提供商，其IP电话设备（如6863i、6865i、6867i、6869i等系列）广泛应用于企业办公、呼叫中心、酒店等场景，提供高清语音通话、SIP协议支持、可编程按键、多线路管理等功能。Mitel IP电话设备的Web管理界面使用默认口令admin/22222，攻击者可利用该默认凭据通过Basic认证直接访问/sysinfo.html等管理页面，获取设备系统信息、网络配置、SIP账号等敏感数据，并可进一步修改设备配置。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-23-0006
- https://baldur.dk/blog/embedded-mitel-exploitation.html
- https://productdocuments.mitel.com/AEM/Applications/Contact%20Center/MiCC-B/9.3%20SP5/SIP/HTML5/content/admin-install/changing_the_default_administrator_password.html
- https://www.pbxmechanic.com/default-passwords-pbx.html
- https://pbxbook.com/other/mitel/sx200pass.html
- https://mitelforums.com/forum/index.php?topic=4710.0
- https://www.mitel.com/sites/default/files/s3_imports/Business%20Phone%20Systems/MiVoice%205000/Technical%20Documentation/8.1/EN/00_MiVoice%205000%20Manager%20-%20Installation%20and%20Configuration.pdf
