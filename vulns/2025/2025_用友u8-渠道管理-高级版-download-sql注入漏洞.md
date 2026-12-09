---
title: 用友U8+渠道管理(高级版) download SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8+渠道管理
published: '2025-07-28 16:24:02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/h9SNtsQz404wJb-iNoD1AmKRlg9xyVD8MhKdS8dk8avYUQLAe02n-NzuAwcKd39FzqsuUv_bQCDN7lIo-IfY806d6_paKwYYotxh05BfrLDDfCLp
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9FgetDeptName%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
- https://www.cnblogs.com/pursue-security/p/17685261.html
- https://zhuanlan.zhihu.com/p/1888250324424316046
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-cloud%20RegisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/137004312
- https://cloud.tencent.com/developer/article/1843616
- https://www.mhtsec.com/347/
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
- https://www.hws.com/help/tech/1915.html
- https://www.ufida168.com/case_detail/2984.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fajaxgetborrowdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-borrowout-ajaxgetborrowdata-sqli.html
- https://cn-sec.com/archives/2219979.html
- https://avd.aliyun.com/detail?id=AVD-2025-1795887
---

# 用友U8+渠道管理(高级版) download SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h9SNtsQz404wJb-iNoD1AmKRlg9xyVD8MhKdS8dk8avYUQLAe02n-NzuAwcKd39FzqsuUv_bQCDN7lIo-IfY806d6_paKwYYotxh05BfrLDDfCLp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+渠道管理
- **收录日期**：2025-07-28 16:24:02
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9FgetDeptName%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
- https://www.cnblogs.com/pursue-security/p/17685261.html
- https://zhuanlan.zhihu.com/p/1888250324424316046
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-cloud%20RegisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/137004312
- https://cloud.tencent.com/developer/article/1843616
- https://www.mhtsec.com/347/
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
- https://www.hws.com/help/tech/1915.html
- https://www.ufida168.com/case_detail/2984.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fajaxgetborrowdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-borrowout-ajaxgetborrowdata-sqli.html
- https://cn-sec.com/archives/2219979.html
- https://avd.aliyun.com/detail?id=AVD-2025-1795887
