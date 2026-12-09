---
title: 金和OA /C6/JHSoft.Web.WorkFlat/CheckPwd.aspx/ XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入,HW-2025
vendor: 金和
product: 金和OA
published: '2025-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9uhMUbnY1w2lBvc6ItvB-1E2ePAJmP_cwe2SjcKfWKBA1UuMHshxIO9w69rR0hOaIf4uwdBlRAInGePsnBwnwlYALKHDsLf7DCw6mGmveG8uRhCe8DftS89vRrfZzWb5TuqBNlJukQ
references:
- https://mrxn.net/jswz/jhsoft-CheckPwd-xxe.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/tag/%E9%87%91%E5%92%8Coa
- https://mrxn.net/jswz/page/15
---

# 金和OA /C6/JHSoft.Web.WorkFlat/CheckPwd.aspx/ XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9uhMUbnY1w2lBvc6ItvB-1E2ePAJmP_cwe2SjcKfWKBA1UuMHshxIO9w69rR0hOaIf4uwdBlRAInGePsnBwnwlYALKHDsLf7DCw6mGmveG8uRhCe8DftS89vRrfZzWb5TuqBNlJukQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入,HW-2025
- **影响产品**：金和OA
- **收录日期**：2025-07-24
- **PoC 状态**：Not yet public

## 描述

金和OA 的 /C6/JHSoft.Web.WorkFlat/CheckPwd.aspx 存在 XML 外部实体注入（XXE）漏洞，攻击者可以通过构造恶意的 XML 请求读取服务器上的敏感文件或发起 SSRF 攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/jhsoft-CheckPwd-xxe.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/tag/%E9%87%91%E5%92%8Coa
- https://mrxn.net/jswz/page/15
