---
title: 明源地产ERP系统 /CgZtbWeb/VisitorWeb/VisitorWeb_XMLHTTP.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱
vendor: 明源云
product: 明源地产ERP系统
published: '2024-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/u09XazCo1e3mq15vuzFAVACR7r3ivjXJ5XSnqlaemT5_EGU2a_qU4KZTgnlrBBwJrhpljKgZ79m37iWnpV8ULuApATD52w01jK-I65p7JOkAVUQaY5SiOdGPFi-MQnvDWdo
references:
- https://github.com/plbplbp/loudong001/blob/main/%E6%98%8E%E6%BA%90%E4%BA%91/%E6%98%8E%E6%BA%90%E4%BA%91ERP%E6%8E%A5%E5%8F%A3VisitorWeb_XMLHTTP.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1960112.html
- https://www.yingjikeji.cn/sys-nd/668.html
- https://cn-sec.com/archives/3775185.html
- https://www.ddpoc.com/poc/DVB-2023-4937.html
- https://github.com/ibaiw/2023Hvv/blob/main/%E6%98%8E%E6%BA%90ERP%E5%AD%98%E5%9C%A8SQL%E6%97%B6%E9%97%B4%E7%9B%B2%E6%B3%A8.md
- https://www.cnblogs.com/0day-li/p/19007085
- https://cn-sec.com/archives/2662871.html
---

# 明源地产ERP系统 /CgZtbWeb/VisitorWeb/VisitorWeb_XMLHTTP.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u09XazCo1e3mq15vuzFAVACR7r3ivjXJ5XSnqlaemT5_EGU2a_qU4KZTgnlrBBwJrhpljKgZ79m37iWnpV8ULuApATD52w01jK-I65p7JOkAVUQaY5SiOdGPFi-MQnvDWdo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱
- **影响产品**：明源地产ERP系统
- **收录日期**：2024-12-27
- **PoC 状态**：Not yet public

## 描述

明源云ERP是一款专门为房地产行业设计的企业资源计划（ERP）系统，集成了财务管理、项目管理、合同管理、采购管理、销售管理等多个模块。该系统的接口 VisitorWeb_XMLHTTP.aspx 存在 SQL 注入漏洞，攻击者可以通过构造恶意 SQL 语句直接执行数据库操作，并将结果回显到响应包中，可能导致敏感数据泄露或数据库被篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/plbplbp/loudong001/blob/main/%E6%98%8E%E6%BA%90%E4%BA%91/%E6%98%8E%E6%BA%90%E4%BA%91ERP%E6%8E%A5%E5%8F%A3VisitorWeb_XMLHTTP.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1960112.html
- https://www.yingjikeji.cn/sys-nd/668.html
- https://cn-sec.com/archives/3775185.html
- https://www.ddpoc.com/poc/DVB-2023-4937.html
- https://github.com/ibaiw/2023Hvv/blob/main/%E6%98%8E%E6%BA%90ERP%E5%AD%98%E5%9C%A8SQL%E6%97%B6%E9%97%B4%E7%9B%B2%E6%B3%A8.md
- https://www.cnblogs.com/0day-li/p/19007085
- https://cn-sec.com/archives/2662871.html
