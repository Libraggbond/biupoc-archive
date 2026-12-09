---
title: 金和C6 CheckPwd.aspx XML外部实体注入漏洞
cve: ''
severity: 高危
type: XML注入
vendor: 金和
product: 金C6
published: '2025-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gM3VR6pdl0lojjAvIy-59Lp7jYiTft1-rrPr8CT0Nl7K__ebyuELeWrYVi2hYUbIq0_GS3_Ezf76LHNy8Z1cQR1N8OSxSDKYlarzWiw
references:
- https://oa22.cn/mis/bbs/showapp.asp?id=32789
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/4308726.html
- https://mrxn.net/jswz/jhsoft-CheckPwd-xxe.html
- https://cn-sec.com/archives/4298238.html
- https://www.ddpoc.com/DVB-2025-9743.html
---

# 金和C6 CheckPwd.aspx XML外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gM3VR6pdl0lojjAvIy-59Lp7jYiTft1-rrPr8CT0Nl7K__ebyuELeWrYVi2hYUbIq0_GS3_Ezf76LHNy8Z1cQR1N8OSxSDKYlarzWiw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML注入
- **影响产品**：金C6
- **收录日期**：2025-07-24
- **PoC 状态**：Not yet public

## 描述

金和OA C6 CheckPwd.aspx接口处存在XML实体注入漏洞，攻击者可利用xxe漏洞获取服务器敏感数据，可读取任意文件以及ssrf攻击，存在一定的安全隐患。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://oa22.cn/mis/bbs/showapp.asp?id=32789
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/4308726.html
- https://mrxn.net/jswz/jhsoft-CheckPwd-xxe.html
- https://cn-sec.com/archives/4298238.html
- https://www.ddpoc.com/DVB-2025-9743.html
