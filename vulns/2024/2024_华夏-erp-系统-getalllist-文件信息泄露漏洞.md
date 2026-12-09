---
title: 华夏 ERP 系统 getAllList 文件信息泄露漏洞
cve: ''
severity: 严重
type: 信息泄露
vendor: ''
product: 华夏ERP系统
published: '2024-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-KAeFf0Hs3aqen_U5G6gpR8jYXB9e7RqWzbROrIBWuQG7fH5zgh_2PwnsrEsU2iPlz8GLmDoEQd1AGCAX9VvNkuodFn3ZYDcvoNmI-MU5Zo
references:
- https://blog.csdn.net/qq_36618918/article/details/135152304
- https://github.com/adysec/POC/blob/main/wpoc/jshERP/jshERP%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/637697219
- https://avd.aliyun.com/detail?id=AVD-2021-888897
- https://stack.chaitin.com/vuldb/detail/4a1a1b49-dc89-4fa3-843b-7bb2469709e1
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-61849
- https://zone.huoxian.cn/d/2784-erp
- https://blog.csdn.net/qq_17754023/article/details/131340697
---

# 华夏 ERP 系统 getAllList 文件信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-KAeFf0Hs3aqen_U5G6gpR8jYXB9e7RqWzbROrIBWuQG7fH5zgh_2PwnsrEsU2iPlz8GLmDoEQd1AGCAX9VvNkuodFn3ZYDcvoNmI-MU5Zo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：信息泄露
- **影响产品**：华夏ERP系统
- **收录日期**：2024-08-21
- **PoC 状态**：Not yet public

## 描述

华夏 ERP 是一个基于SpringBoot框架和 SaaS模式的系统。华夏 ERP 存在帐号密码泄露漏洞，攻击者可利用该漏洞获取系统所有账号密码从而登录系统进行恶意攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_36618918/article/details/135152304
- https://github.com/adysec/POC/blob/main/wpoc/jshERP/jshERP%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/637697219
- https://avd.aliyun.com/detail?id=AVD-2021-888897
- https://stack.chaitin.com/vuldb/detail/4a1a1b49-dc89-4fa3-843b-7bb2469709e1
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-61849
- https://zone.huoxian.cn/d/2784-erp
- https://blog.csdn.net/qq_17754023/article/details/131340697
