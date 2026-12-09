---
title: AudioCodes /UE/Login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: AudioCodes
published: '2026-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/d9_8NUxQz_7D3uIes4O43tUaBmemTqSIwv-Qplu4yY-xh9DDbp-3uEXBOEfLf0z17vVk05QTlP3zah0a6_l4S5MV
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/audiocodes/audiocodes-default-login.yaml
- https://raw.githubusercontent.com/nnposter/nndefaccts/master/http-default-accounts-fingerprints-nndefaccts.lua
- https://blog.csdn.net/bingyuCF/article/details/132010352
- https://techdocs.audiocodes.com/session-border-controller-sbc/security/version-740/Content/Security/Change%20Default%20Management.htm
- http://blog.ucomsgeek.com/2017/07/powershell-script-to-backup-audiocodes.html
- https://feedly.com/cve/vendors/audiocodes
---

# AudioCodes /UE/Login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d9_8NUxQz_7D3uIes4O43tUaBmemTqSIwv-Qplu4yY-xh9DDbp-3uEXBOEfLf0z17vVk05QTlP3zah0a6_l4S5MV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：AudioCodes
- **收录日期**：2026-01-09
- **PoC 状态**：Not yet public

## 描述

AudioCodes 设备的 /UE/Login 接口存在默认口令漏洞，系统在出厂或部分部署场景中保留了弱口令或默认账号密码，攻击者可直接使用默认凭证登录管理后台，从而获取设备管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/audiocodes/audiocodes-default-login.yaml
- https://raw.githubusercontent.com/nnposter/nndefaccts/master/http-default-accounts-fingerprints-nndefaccts.lua
- https://blog.csdn.net/bingyuCF/article/details/132010352
- https://techdocs.audiocodes.com/session-border-controller-sbc/security/version-740/Content/Security/Change%20Default%20Management.htm
- http://blog.ucomsgeek.com/2017/07/powershell-script-to-backup-audiocodes.html
- https://feedly.com/cve/vendors/audiocodes
