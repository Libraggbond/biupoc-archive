---
title: AstrBot 存在未授权访问漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: AstrBot
published: '2025-11-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1SQepgscJO4mTQsfIq-B0dIeGFypG2IBrm5AC6AyLuzyqzboNAXqub849UryUZv29rfBajEiuJGVw7LlNaU
references:
- https://adg.csdn.net/6952287f5b9f5f31781b26e1.html
- https://zhuanlan.zhihu.com/p/1974146792665927764
- https://www.oscs1024.com/hd/MPS-htiq-8os9
- https://idocdown.com/app/articles/blogs/detail/16880
- https://idocdown.com/app/articles/blogs/detail/17465
- https://blog.csdn.net/nnn2188185/article/details/148751092
- https://newreleases.io/project/github/AstrBotDevs/AstrBot/release/v3.5.13
- https://security.snyk.io/vuln/SNYK-PYTHON-ASTRBOT-14038276
- https://www.miggo.io/vulnerability-database/cve/CVE-2025-55449
- https://github.com/AstrBotDevs/AstrBot/issues/3774
---

# AstrBot 存在未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1SQepgscJO4mTQsfIq-B0dIeGFypG2IBrm5AC6AyLuzyqzboNAXqub849UryUZv29rfBajEiuJGVw7LlNaU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：AstrBot
- **收录日期**：2025-11-20
- **PoC 状态**：Not yet public

## 描述

由于 AstrBot 使用了固定的 JWT 签名密钥，攻击者可利用该密钥伪造任意有效的 JWT认证令牌，完全绕过身份验证机制。成功绕过认证后，攻击者可访问插件管理接口，通过上传恶意的 Python 插件文件实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://adg.csdn.net/6952287f5b9f5f31781b26e1.html
- https://zhuanlan.zhihu.com/p/1974146792665927764
- https://www.oscs1024.com/hd/MPS-htiq-8os9
- https://idocdown.com/app/articles/blogs/detail/16880
- https://idocdown.com/app/articles/blogs/detail/17465
- https://blog.csdn.net/nnn2188185/article/details/148751092
- https://newreleases.io/project/github/AstrBotDevs/AstrBot/release/v3.5.13
- https://security.snyk.io/vuln/SNYK-PYTHON-ASTRBOT-14038276
- https://www.miggo.io/vulnerability-database/cve/CVE-2025-55449
- https://github.com/AstrBotDevs/AstrBot/issues/3774
