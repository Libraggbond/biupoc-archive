---
title: 用友U8 OA checkWaitdo SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8+
published: '2024-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IIMxidqSnw0FQXbP66zZS5uUe9_Ir4MxFNlAUDuh_MMG3raEM6Avnwjl-4ipTTNARzr8EvTSHye28cvJcBCWWA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17685261.html
- https://blog.csdn.net/weixin_43263566/article/details/141507368
- https://zhuanlan.zhihu.com/p/501515796
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9FgetDeptName%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-servicequotation-checkselectworksheet-sqli.html
- https://starmap.dbappsecurity.com.cn/info/7219
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20U8%20OA%20test.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://rivers.chaitin.cn/blog/cq70jnqp1rhtmlvvdps0
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2015-0105038
---

# 用友U8 OA checkWaitdo SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IIMxidqSnw0FQXbP66zZS5uUe9_Ir4MxFNlAUDuh_MMG3raEM6Avnwjl-4ipTTNARzr8EvTSHye28cvJcBCWWA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+
- **收录日期**：2024-07-22
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17685261.html
- https://blog.csdn.net/weixin_43263566/article/details/141507368
- https://zhuanlan.zhihu.com/p/501515796
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9FgetDeptName%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-servicequotation-checkselectworksheet-sqli.html
- https://starmap.dbappsecurity.com.cn/info/7219
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20U8%20OA%20test.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://rivers.chaitin.cn/blog/cq70jnqp1rhtmlvvdps0
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2015-0105038
