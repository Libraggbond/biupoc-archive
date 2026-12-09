---
title: 用友U8 CRM 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8+
published: '2025-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PL_1vqObwGGXrsxjJ0scu8MG3rmBPf3HhcdHiIY_1mizeZTduQjIqj9_xJbeX65Y_nDgWmwtcKOvwyEzPw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9FgetDeptName%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8+CRM%E7%B3%BB%E7%BB%9Fleadconversion.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-pub-objectview-ID-sqli.html
- https://zhuanlan.zhihu.com/p/1888250324424316046
- https://www.hws.com/help/tech/1915.html
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
- https://blog.csdn.net/qq_41904294/article/details/144147217
- https://www.ufida168.com/case_detail/3445.html
- https://cn-sec.com/archives/3491696.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Ffillbacksetting.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://juejin.cn/post/7472735368924790794
- https://www.yingjikeji.cn/sys-nd/685.html
- https://mrxn.net/jswz/yonyon-u8crm-borrowout-ajaxgetborrowdata-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E6%8E%A5%E5%8F%A3rellistname.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ufida168.com/case_detail/3694.html
- https://cn-sec.com/archives/3986855.html
---

# 用友U8 CRM 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PL_1vqObwGGXrsxjJ0scu8MG3rmBPf3HhcdHiIY_1mizeZTduQjIqj9_xJbeX65Y_nDgWmwtcKOvwyEzPw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+
- **收录日期**：2025-06-13
- **PoC 状态**：Not yet public

## 描述

用友U8 CRM是一款企业级客户关系管理系统，旨在帮助企业高效管理客户关系、提升销售业绩和提供优质的客户服务。该漏洞存在于用友U8CRM系统的/ajax/getufnumber.php文件的GetDefContactByAccount方法中，未经身份验证的攻击者可以通过漏洞执行任意SQL语句。攻击者可以利用该漏洞获取数据库中的敏感信息（如管理员后台密码、用户个人信息），甚至在高权限情况下向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9FgetDeptName%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8+CRM%E7%B3%BB%E7%BB%9Fleadconversion.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-pub-objectview-ID-sqli.html
- https://zhuanlan.zhihu.com/p/1888250324424316046
- https://www.hws.com/help/tech/1915.html
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
- https://blog.csdn.net/qq_41904294/article/details/144147217
- https://www.ufida168.com/case_detail/3445.html
- https://cn-sec.com/archives/3491696.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Ffillbacksetting.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://juejin.cn/post/7472735368924790794
- https://www.yingjikeji.cn/sys-nd/685.html
- https://mrxn.net/jswz/yonyon-u8crm-borrowout-ajaxgetborrowdata-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E6%8E%A5%E5%8F%A3rellistname.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ufida168.com/case_detail/3694.html
- https://cn-sec.com/archives/3986855.html
