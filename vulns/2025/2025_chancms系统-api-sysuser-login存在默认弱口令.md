---
title: ChanCMS系统/api/sysUser/login存在默认弱口令
cve: ''
severity: 中危
type: 弱口令
vendor: ''
product: ChanCMS系统
published: '2025-09-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9XezFumhq0sGw0GHC9d8uVMBh8KJRg75b3tiS1-tCI2Z0fFOW8jIelCj5RSskCXp9QUzU_Z0hlzGDwJhuc_ccelWxqOl6NPP3wj93PCHew
references:
- https://ddpoc.com/DVB-2025-10161.html
---

# ChanCMS系统/api/sysUser/login存在默认弱口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9XezFumhq0sGw0GHC9d8uVMBh8KJRg75b3tiS1-tCI2Z0fFOW8jIelCj5RSskCXp9QUzU_Z0hlzGDwJhuc_ccelWxqOl6NPP3wj93PCHew) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：弱口令
- **影响产品**：ChanCMS系统
- **收录日期**：2025-09-05
- **PoC 状态**：Not yet public

## 描述

chanCMS系统的/api/sysUser/login接口用于用户身份认证，攻击者通过使用系统默认或常见的弱口令组合，可直接绕过身份验证机制登录系统后台，获取敏感操作权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10161.html
