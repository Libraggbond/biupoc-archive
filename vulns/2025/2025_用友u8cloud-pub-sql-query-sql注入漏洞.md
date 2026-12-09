---
title: 用友U8Cloud pub.sql.query SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1x-XQpW1lUIY84bXIpehUcfmX9JUUFgBl-tpjCKOsem6K8aeUz4TaFUsxLeTXrcboAzFn8wR-xC_f4FW-jBC7-mMsMw
references:
- https://www.ufida168.com/case_detail/2981.html
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasureQResultAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ihonker.com/thread-32826-1-1.html
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://cn-sec.com/archives/2678606.html
- https://www.mhtsec.com/309/
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-cloud%20RegisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhi.oscs1024.com/42753.html
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
---

# 用友U8Cloud pub.sql.query SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1x-XQpW1lUIY84bXIpehUcfmX9JUUFgBl-tpjCKOsem6K8aeUz4TaFUsxLeTXrcboAzFn8wR-xC_f4FW-jBC7-mMsMw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2025-01-03
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/2981.html
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasureQResultAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ihonker.com/thread-32826-1-1.html
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://cn-sec.com/archives/2678606.html
- https://www.mhtsec.com/309/
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-cloud%20RegisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhi.oscs1024.com/42753.html
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
