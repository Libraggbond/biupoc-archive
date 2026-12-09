---
title: 致翔OA /OpenWindows/open_juese.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 致翔OA
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TlwcDq_KKtmupZkRIKE7-Rk9s7TYfoEHssxUmr8dz37u2SGuJTvT1WnXXzCgEUMLqA_up6rGovmf95ODZuW1-K3GZnMSaMWNZrCegeG_
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E8%87%B4%E7%BF%94OA/%E8%87%B4%E7%BF%94OA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3open_juese%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859890787385131010
- https://blog.csdn.net/2303_77176437/article/details/143507627
- https://cn-sec.com/archives/3438374.html
- https://cn-sec.com/archives/3465715.html
- https://ddpoc.com/DVB-2024-8502.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%87%B4%E7%BF%94OA-msglog.aspx-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 致翔OA /OpenWindows/open_juese.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TlwcDq_KKtmupZkRIKE7-Rk9s7TYfoEHssxUmr8dz37u2SGuJTvT1WnXXzCgEUMLqA_up6rGovmf95ODZuW1-K3GZnMSaMWNZrCegeG_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：致翔OA
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

致翔OA系统在 /OpenWindows/open_juese.aspx 页面存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句来获取数据库中的敏感信息或执行任意SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E8%87%B4%E7%BF%94OA/%E8%87%B4%E7%BF%94OA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3open_juese%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859890787385131010
- https://blog.csdn.net/2303_77176437/article/details/143507627
- https://cn-sec.com/archives/3438374.html
- https://cn-sec.com/archives/3465715.html
- https://ddpoc.com/DVB-2024-8502.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%87%B4%E7%BF%94OA-msglog.aspx-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
