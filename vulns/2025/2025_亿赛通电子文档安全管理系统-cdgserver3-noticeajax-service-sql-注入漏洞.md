---
title: 亿赛通电子文档安全管理系统 /CDGServer3/NoticeAjax;Service SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yRn4FG4QuyKaBcapGQnbAcs6tfw18Pe1UBGEVPgsQm97MKFsOarh4aA5S2Rc9Fy20IOaGKfRrYEJS7O9hL14FzIGWpxacinRAyHY8atvoLxF8TTY_E72rKuARevl-QQ_QkYd_2Fq-vjBEyoyd-70q9NK
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FNoticeAjax%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6967.html
- https://cloud.tencent.com/developer/article/2441247
- https://cn-sec.com/archives/3622893.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yisaitong/yisaitong-NoticeAjax-sqli.yaml
- https://www.secevery.com/toBugInfo?id=1815267493393113089
---

# 亿赛通电子文档安全管理系统 /CDGServer3/NoticeAjax;Service SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yRn4FG4QuyKaBcapGQnbAcs6tfw18Pe1UBGEVPgsQm97MKFsOarh4aA5S2Rc9Fy20IOaGKfRrYEJS7O9hL14FzIGWpxacinRAyHY8atvoLxF8TTY_E72rKuARevl-QQ_QkYd_2Fq-vjBEyoyd-70q9NK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统是一款专为机关、金融及企事业单位设计的电子文档安全管理软件，提供全生命周期的数据保护。其 /CDGServer3/NoticeAjax;Service 接口存在 SQL 注入漏洞，攻击者可以通过构造特定的 POST 请求，利用该漏洞对数据库执行任意 SQL 操作。攻击者可以通过注入 WAITFOR DELAY 命令，导致数据库响应时间延迟，从而确认 SQL 注入的成功。此漏洞可能导致数据库中的敏感信息泄露、篡改或删除，严重威胁系统的安全性和数据完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FNoticeAjax%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6967.html
- https://cloud.tencent.com/developer/article/2441247
- https://cn-sec.com/archives/3622893.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yisaitong/yisaitong-NoticeAjax-sqli.yaml
- https://www.secevery.com/toBugInfo?id=1815267493393113089
