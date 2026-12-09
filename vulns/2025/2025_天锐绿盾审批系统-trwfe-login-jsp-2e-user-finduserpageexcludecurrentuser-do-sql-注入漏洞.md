---
title: 天锐绿盾审批系统 trwfe/login.jsp/.%2e/user/findUserPageExcludeCurrentUser.do SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2025-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ka36stzTbLAZdOyGMYP5-WUW_fGIFEmAQbQxnbr2_Q5WwAbzq7JNWI98OiOPN5ExQOCm9vIIK959nVROOTJLwFxvuefEXxC5jb-URz6oVJctgfeg3NXyXjFM5KDL-yQfoXS3-aVtBmWxf34KrZqVSRMactvlI39rxsLCrlA
references:
- https://mrxn.net/jswz/trwfe-findUserPageExcludeCurrentUser-sqli.html
- https://cn-sec.com/archives/4791714.html
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
- https://www.ddpoc.com/DVB-2023-5564.html
---

# 天锐绿盾审批系统 trwfe/login.jsp/.%2e/user/findUserPageExcludeCurrentUser.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ka36stzTbLAZdOyGMYP5-WUW_fGIFEmAQbQxnbr2_Q5WwAbzq7JNWI98OiOPN5ExQOCm9vIIK959nVROOTJLwFxvuefEXxC5jb-URz6oVJctgfeg3NXyXjFM5KDL-yQfoXS3-aVtBmWxf34KrZqVSRMactvlI39rxsLCrlA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2025-12-19
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统中的/trwfe/login.jsp/.%2e/user/findUserPageExcludeCurrentUser.do接口存在SQL注入漏洞，该接口用于加载系统菜单模块页面，由于未对sort参数进行严格的输入校验和参数化处理，攻击者可构造恶意SQL语句片段注入到请求参数中，利用MySQL的sleep函数实现时间盲注，窃取数据库敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-findUserPageExcludeCurrentUser-sqli.html
- https://cn-sec.com/archives/4791714.html
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
- https://www.ddpoc.com/DVB-2023-5564.html
