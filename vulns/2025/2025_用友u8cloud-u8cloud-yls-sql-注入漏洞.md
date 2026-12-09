---
title: 用友U8Cloud /u8cloud/yls SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友U8Cloud
published: '2025-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rbWvQh3GIpKb9-uNIFPM_56e_JcWjsRSTAWyEpFx2TNQzX1W15NB20h3BjPe98awkZ9mhg5HmEYSFXwD8A-324w3
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-cloud%20RegisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.aqtd.com/nd.jsp?id=5364
- https://www.ihonker.com/thread-32826-1-1.html
- https://starmap.dbappsecurity.com.cn/info/7219
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
- https://juejin.cn/post/7317844669228302371
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://zhi.oscs1024.com/42753.html
- https://comate.baidu.com/zh/page/vj2gzmux9gm
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_42067124/article/details/134783467
- https://www.mhtsec.com/309/
---

# 用友U8Cloud /u8cloud/yls SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rbWvQh3GIpKb9-uNIFPM_56e_JcWjsRSTAWyEpFx2TNQzX1W15NB20h3BjPe98awkZ9mhg5HmEYSFXwD8A-324w3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友U8Cloud
- **收录日期**：2025-12-19
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud是一款企业管理软件，广泛应用于财务、供应链、生产制造等领域。该漏洞存在于接口{{{backquote}}}/u8cloud/openapi/ce.paper.query{{{backquote}}}中，攻击者可以通过构造恶意的SQL语句，利用该漏洞获取数据库中的敏感信息，甚至可能对数据库进行修改或删除操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-cloud%20RegisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.aqtd.com/nd.jsp?id=5364
- https://www.ihonker.com/thread-32826-1-1.html
- https://starmap.dbappsecurity.com.cn/info/7219
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
- https://juejin.cn/post/7317844669228302371
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://zhi.oscs1024.com/42753.html
- https://comate.baidu.com/zh/page/vj2gzmux9gm
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_42067124/article/details/134783467
- https://www.mhtsec.com/309/
