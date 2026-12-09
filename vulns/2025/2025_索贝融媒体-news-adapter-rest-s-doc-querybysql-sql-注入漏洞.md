---
title: 索贝融媒体 /news-adapter/rest/s/doc/queryBySQL SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 索贝
product: 索贝融媒体
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/E71kZ7un8Dya1iqQiXVLArPQG63DKhLHWTA03M2vqzxdpIvkNeTBRaWFVccEZxfQlgmyHegnsqD3dbKXgy0MbBdh7p9ZYriRvM_PEOcjiaFFVQ79k2TgfNxQi44
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93search%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93restore%20%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859196223271780353
- https://mrxn.net/jswz/sobey-TestInt-reUploadBase64-sqli.html
- https://mrxn.net/jswz/sobey-relacontentids-list-sqli.html
- https://www.ddpoc.com/DVB-2024-8478.html
- https://mrxn.net/jswz/sobey-Articlelist-getList-sqli.html
- https://ddpoc.com/DVB-2025-9963.html
- https://cn-sec.com/archives/4360621.html
- https://mrxn.net/jswz/sobey-WXArticleInt-logicdelete-sqli.html
---

# 索贝融媒体 /news-adapter/rest/s/doc/queryBySQL SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E71kZ7un8Dya1iqQiXVLArPQG63DKhLHWTA03M2vqzxdpIvkNeTBRaWFVccEZxfQlgmyHegnsqD3dbKXgy0MbBdh7p9ZYriRvM_PEOcjiaFFVQ79k2TgfNxQi44) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：索贝融媒体
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

该漏洞存在于索贝融媒体系统的 /news-adapter/rest/s/doc/queryBySQL 接口中，可能允许攻击者通过构造恶意SQL语句，获取数据库中的敏感信息，甚至对数据库进行篡改或破坏，导致严重的安全问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93search%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93restore%20%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859196223271780353
- https://mrxn.net/jswz/sobey-TestInt-reUploadBase64-sqli.html
- https://mrxn.net/jswz/sobey-relacontentids-list-sqli.html
- https://www.ddpoc.com/DVB-2024-8478.html
- https://mrxn.net/jswz/sobey-Articlelist-getList-sqli.html
- https://ddpoc.com/DVB-2025-9963.html
- https://cn-sec.com/archives/4360621.html
- https://mrxn.net/jswz/sobey-WXArticleInt-logicdelete-sqli.html
