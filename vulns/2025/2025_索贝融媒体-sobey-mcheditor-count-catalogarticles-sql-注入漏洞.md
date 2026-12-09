---
title: 索贝融媒体 /sobey-mchEditor/count/catalogArticles SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 索贝
product: 索贝融媒体
published: '2025-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S-_FF1XmFQn9tM4uV047Z6JL5wSUzvW4Nq5nMkcRX_D8sKuwtdac45pZfwoWX3Hm_sk5_5iGHeiYe_8-gJQvgX2f9tFzdowJ9cY534sHhskqJZWg0_Pi6UOViKCmOWhXCIc
references:
- https://mrxn.net/jswz/sobey-count-catalogArticles-sqli.html
- https://mrxn.net/page/12
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93restore%20%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 索贝融媒体 /sobey-mchEditor/count/catalogArticles SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S-_FF1XmFQn9tM4uV047Z6JL5wSUzvW4Nq5nMkcRX_D8sKuwtdac45pZfwoWX3Hm_sk5_5iGHeiYe_8-gJQvgX2f9tFzdowJ9cY534sHhskqJZWg0_Pi6UOViKCmOWhXCIc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：索贝融媒体
- **收录日期**：2025-09-26
- **PoC 状态**：Not yet public

## 描述

索贝融媒体是一款用于媒体内容管理的系统。该系统的/sobey-mchEditor/count/catalogArticles接口存在SQL注入漏洞，由于未对用户输入的id参数进行过滤，攻击者可通过构造恶意SQL语句直接操作数据库，可能导致敏感信息泄露或数据库被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sobey-count-catalogArticles-sqli.html
- https://mrxn.net/page/12
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93restore%20%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
