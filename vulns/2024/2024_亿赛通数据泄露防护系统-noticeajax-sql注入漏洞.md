---
title: 亿赛通数据泄露防护系统 NoticeAjax SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: 亿赛通数据泄露防护系统NoticeAjax
published: '2024-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xLa6FstN9PuvUzfsl7BQPA5dJ956DT-oFDjJ7HaH4Igm9n4XCpWdc2r-kFpNxj0qPuw2FFz9mufsKzddjzDK_banmUrKpoUZ_k0ndIxolJMFC7tCnLfT
references:
- https://cloud.tencent.com/developer/article/2441247
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FNoticeAjax%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1815267493393113089
- https://www.ddpoc.com/DVB-2024-6967.html
- https://cn-sec.com/archives/3622893.html
- http://16hangbo.com/jsrz/956.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yisaitong/yisaitong-NoticeAjax-sqli.yaml
- https://www.esafenet.com/
- https://zhuanlan.zhihu.com/p/2000738335275106640
---

# 亿赛通数据泄露防护系统 NoticeAjax SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xLa6FstN9PuvUzfsl7BQPA5dJ956DT-oFDjJ7HaH4Igm9n4XCpWdc2r-kFpNxj0qPuw2FFz9mufsKzddjzDK_banmUrKpoUZ_k0ndIxolJMFC7tCnLfT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：亿赛通数据泄露防护系统NoticeAjax
- **收录日期**：2024-07-24
- **PoC 状态**：Not yet public

## 描述

亿赛通数据泄露防护系统存在SQL注入漏洞。此漏洞由于 NoticeAjax 对用户输入的数据缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/2441247
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FNoticeAjax%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1815267493393113089
- https://www.ddpoc.com/DVB-2024-6967.html
- https://cn-sec.com/archives/3622893.html
- http://16hangbo.com/jsrz/956.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yisaitong/yisaitong-NoticeAjax-sqli.yaml
- https://www.esafenet.com/
- https://zhuanlan.zhihu.com/p/2000738335275106640
