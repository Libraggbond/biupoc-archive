---
title: 大华智慧园区综合管理平台 user_getUserInfoByUserName.action 信息泄漏漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: 大华
product: 大华智慧园区综合管理平台
published: '2024-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JE9il-8NnHKYibtp82QY0bknaoldK8MzxTfS_7SG5uheRME58dIM5lvRv5nAVpFED1LYH9hgVY18BPHew9Qft2IM-kNjUH_5te3bJY0uLt9mTWfB1Os5WY_Tal4gL_92U6Pp2BkOUUpN6X6j6TBxuQ
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E5%A4%A7%E5%8D%8E-%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-user_getUserInfoByUserName.action-%E8%B4%A6%E5%8F%B7%E5%AF%86%E7%A0%81%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17663930.html
- https://peiqi.wgpsec.org/wiki/iot/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%20%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20user_getUserInfoByUserName.action%20%E8%B4%A6%E5%8F%B7%E5%AF%86%E7%A0%81%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.html
---

# 大华智慧园区综合管理平台 user_getUserInfoByUserName.action 信息泄漏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JE9il-8NnHKYibtp82QY0bknaoldK8MzxTfS_7SG5uheRME58dIM5lvRv5nAVpFED1LYH9hgVY18BPHew9Qft2IM-kNjUH_5te3bJY0uLt9mTWfB1Os5WY_Tal4gL_92U6Pp2BkOUUpN6X6j6TBxuQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：大华智慧园区综合管理平台
- **收录日期**：2024-08-02
- **PoC 状态**：Not yet public

## 描述

大华智慧园区解决方案围绕运营管理、综合安防、便捷通行、协同办公等多个业务领域展开，依托AI、物联网、大数据技术实现园区管理数字化升级，实现安全等级提升、工作效率提升、管理成本下降。攻击者通过 user_getUserInfoByUserName.action 读取系统敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E5%A4%A7%E5%8D%8E-%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-user_getUserInfoByUserName.action-%E8%B4%A6%E5%8F%B7%E5%AF%86%E7%A0%81%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17663930.html
- https://peiqi.wgpsec.org/wiki/iot/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%20%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20user_getUserInfoByUserName.action%20%E8%B4%A6%E5%8F%B7%E5%AF%86%E7%A0%81%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.html
