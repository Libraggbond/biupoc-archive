---
title: 东胜物流软件 /Account/Chfee_hexiao/GetDataList SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: 东胜
product: 东胜物流软件
published: '2025-07-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5q-Uwl5DUjqTHFA0Y2VV8o4bXqngFARWR8WxiOKlRNWUeSmz18GxRzxqlsVEqeIBVF95ALChqRDDHhSUlc65jRJAgGvIcScIUd6FU89AB3alPVAMixHOXlly1LqD6FNY
references:
- https://mrxn.net/jswz/dongsheng-Account-Chfee_hexiao-GetDataList-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.xtcaq.com/nd.jsp?id=9446
- https://www.wlaqsys.com/archives/12159
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetDataListCA%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3423519.html
- https://starmap.dbappsecurity.com.cn/info/7130
- https://www.secevery.com/toBugInfo?id=1856621757140353025
- https://itec.tsyzh.edu.cn/info/1005/1100.htm
---

# 东胜物流软件 /Account/Chfee_hexiao/GetDataList SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5q-Uwl5DUjqTHFA0Y2VV8o4bXqngFARWR8WxiOKlRNWUeSmz18GxRzxqlsVEqeIBVF95ALChqRDDHhSUlc65jRJAgGvIcScIUd6FU89AB3alPVAMixHOXlly1LqD6FNY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：东胜物流软件
- **收录日期**：2025-07-28
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是一款专为物流行业设计的管理软件，提供高效的物流管理解决方案。该软件的 /Account/Chfee_hexiao/GetDataList 接口存在SQL注入漏洞，攻击者可以通过发送特制的请求，利用该漏洞获取数据库中的敏感信息，可能导致数据泄露和系统被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/dongsheng-Account-Chfee_hexiao-GetDataList-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.xtcaq.com/nd.jsp?id=9446
- https://www.wlaqsys.com/archives/12159
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetDataListCA%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3423519.html
- https://starmap.dbappsecurity.com.cn/info/7130
- https://www.secevery.com/toBugInfo?id=1856621757140353025
- https://itec.tsyzh.edu.cn/info/1005/1100.htm
