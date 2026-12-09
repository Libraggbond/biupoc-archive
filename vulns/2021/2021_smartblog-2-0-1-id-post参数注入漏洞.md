---
title: SmartBlog 2.0.1 id_post参数注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: SmartBlog
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c_sE8WgMMWdFXTJVR1LhSAQ_eDlFSXoDmdHsblHEQ6Sa8niFlV2M6bdxekLqkEYpsBaX2eDNyhmhIQnIfIdBUlkM
references:
- https://www.ddpoc.com/DVB-2021-2214.html
---

# SmartBlog 2.0.1 id_post参数注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c_sE8WgMMWdFXTJVR1LhSAQ_eDlFSXoDmdHsblHEQ6Sa8niFlV2M6bdxekLqkEYpsBaX2eDNyhmhIQnIfIdBUlkM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SmartBlog
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

SmartDataSoft是著名的Web开发公司之一，作为具有各种主题和插件开发服务的杰出作者，在Envato市场上享有盛誉。其中SmartBlog 2.0.1index.php id_post参数存在注入漏洞，攻击者可通过漏洞获取数据库信息，甚至借此获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2214.html
