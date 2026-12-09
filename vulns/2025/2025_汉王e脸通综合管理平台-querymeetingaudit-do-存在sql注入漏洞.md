---
title: 汉王e脸通综合管理平台 queryMeetingAudit.do 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F1oa50uPgJB7gyCW45rASx5xnHDaT5HhGlP-n_pCShCJFTTeZypQdQRggX-nGRjoB6OrmSVcYe5-kio14O0-RTG1t_vgXhr2k4arxAVFKlg_a37eSW6rNThv-UsW1GDlV0iPdXE
references:
- https://mrxn.net/jswz/hanvon-efacego-queryMeetingAudit-sqli.html
- https://ddpoc.com/DVB-2025-9704.html
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
- https://cn-sec.com/archives/4325564.html
- https://ddpoc.com/news.html
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E6%B1%89%E7%8E%8B%E4%BA%BA%E8%84%B8%E8%80%83%E5%8B%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20Check%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 汉王e脸通综合管理平台 queryMeetingAudit.do 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F1oa50uPgJB7gyCW45rASx5xnHDaT5HhGlP-n_pCShCJFTTeZypQdQRggX-nGRjoB6OrmSVcYe5-kio14O0-RTG1t_vgXhr2k4arxAVFKlg_a37eSW6rNThv-UsW1GDlV0iPdXE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-21
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台 queryMeetingAudit.do 存在SQL注入漏洞，攻击者可以利用该漏洞获取数据库敏感信息，进而控制整个系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-queryMeetingAudit-sqli.html
- https://ddpoc.com/DVB-2025-9704.html
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
- https://cn-sec.com/archives/4325564.html
- https://ddpoc.com/news.html
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E6%B1%89%E7%8E%8B%E4%BA%BA%E8%84%B8%E8%80%83%E5%8B%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20Check%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
