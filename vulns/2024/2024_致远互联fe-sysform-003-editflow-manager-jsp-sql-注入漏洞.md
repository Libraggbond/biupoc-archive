---
title: 致远互联FE /sysform/003/editflow_manager.jsp SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 致远
product: 致远互联FE
published: '2024-04-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JOF9d1uIVldbmnDW6vcZ6psrkMfLit9zQGafp-dsfDn-HQlGa2MwMb1ZamlPB2QVd0GIPC2PVErk6eGnXCqANiA9kq8AvDa3adSaWGqw8gf5fsG-8Mf1IbTlWt0
references:
- https://gobysec.net/updates#SEEYON-FE
---

# 致远互联FE /sysform/003/editflow_manager.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JOF9d1uIVldbmnDW6vcZ6psrkMfLit9zQGafp-dsfDn-HQlGa2MwMb1ZamlPB2QVd0GIPC2PVErk6eGnXCqANiA9kq8AvDa3adSaWGqw8gf5fsG-8Mf1IbTlWt0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：致远互联FE
- **收录日期**：2024-04-19
- **PoC 状态**：Not yet public

## 描述

致远互联FE协作办公平台是一款为企业提供全方位协同办公解决方案的产品。它集成了多个功能模块，旨在帮助企业实现高效的只团队协作、信息共享和文档管理。致远互联FE协作办公平台/sysform/003/editflow_manager.jsp存在SQL注入漏洞，攻击者通过权限绕过可以在未授权情况下访问editflow_manager.jsp文件，通过此漏洞执行sql命令，获取数据库敏感信息。&nbsp;

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#SEEYON-FE
