---
title: 用友U8 Cloud /u8cloud/openapi/tb.bx.query SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2026-04-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I6f6orBynMnnlFVhfyrePidw9eiYhk9-qCczBUFzha95kqu-rXSrqceucHqOk26AdfLnJK-2PilY2D76hBOhzQRchHU7zOG63aFj6Ld7Q_vMTe8
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ufida168.com/case_detail/2981.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8cloud%E6%8E%A5%E5%8F%A3MeasureQueryByToolAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasureQResultAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36334672/article/details/137110954
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
---

# 用友U8 Cloud /u8cloud/openapi/tb.bx.query SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I6f6orBynMnnlFVhfyrePidw9eiYhk9-qCczBUFzha95kqu-rXSrqceucHqOk26AdfLnJK-2PilY2D76hBOhzQRchHU7zOG63aFj6Ld7Q_vMTe8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2026-04-17
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud是用友网络科技股份有限公司面向中小企业推出的云ERP管理平台，集财务、供应链、生产制造、人力资源、客户关系管理等核心业务于一体，支持企业全面数字化转型。该平台采用B/S架构，支持多组织、多账簿、多币种管理，广泛应用于制造、商贸、服务等行业。用友U8 Cloud存在SQL注入漏洞，攻击者可以通过构造恶意的deptid参数，执行任意SQL语句，导致数据库信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ufida168.com/case_detail/2981.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8cloud%E6%8E%A5%E5%8F%A3MeasureQueryByToolAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasureQResultAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36334672/article/details/137110954
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
