---
title: 微信公众平台无限回调系统 /user/ajax.php SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: ''
product: 微信公众平台
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NjI3Rec8ejhoTT8IbCqX6NXkHmwtPoKCG-3cc7Z4HO1eH5c_F801Fj8PkKLhEr0B9aeXuGpl8DcKSm72Y6wFNnAvEGyaUGDJ11MrYs9Lsc594edhwPhbUy--iQtrlwU
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%85%AC%E4%BC%97%E5%8F%B7%E6%97%A0%E9%99%90%E5%9B%9E%E8%B0%83%E7%B3%BB%E7%BB%9F/%E5%85%AC%E4%BC%97%E5%8F%B7%E6%97%A0%E9%99%90%E5%9B%9E%E8%B0%83%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3siteUrl%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43167326/article/details/140512162
- https://www.cnblogs.com/fengzun/articles/18327699
- https://www.ddpoc.com/DVB-2024-7471.html
- https://www.secevery.com/toBugInfo?id=1821021874235285505
- https://devpress.csdn.net/v1/article/detail/140687445
- https://github.com/zan8in/wy876-POC/blob/main/%E5%85%AC%E4%BC%97%E5%8F%B7%E6%97%A0%E9%99%90%E5%9B%9E%E8%B0%83%E7%B3%BB%E7%BB%9F/%E5%85%AC%E4%BC%97%E5%8F%B7%E6%97%A0%E9%99%90%E5%9B%9E%E8%B0%83%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3siteUrl%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2946600.html
---

# 微信公众平台无限回调系统 /user/ajax.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NjI3Rec8ejhoTT8IbCqX6NXkHmwtPoKCG-3cc7Z4HO1eH5c_F801Fj8PkKLhEr0B9aeXuGpl8DcKSm72Y6wFNnAvEGyaUGDJ11MrYs9Lsc594edhwPhbUy--iQtrlwU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：微信公众平台
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

微信公众平台无限回调系统是一种旨在提升企业客户服务体验和运营效率的工具。该系统通过一系列智能化和自动化的功能，帮助企业与用户之间建立更加便捷、高效的沟通桥梁。微信公众平台无限回调系统 /user/ajax.php 接口存在SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%85%AC%E4%BC%97%E5%8F%B7%E6%97%A0%E9%99%90%E5%9B%9E%E8%B0%83%E7%B3%BB%E7%BB%9F/%E5%85%AC%E4%BC%97%E5%8F%B7%E6%97%A0%E9%99%90%E5%9B%9E%E8%B0%83%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3siteUrl%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43167326/article/details/140512162
- https://www.cnblogs.com/fengzun/articles/18327699
- https://www.ddpoc.com/DVB-2024-7471.html
- https://www.secevery.com/toBugInfo?id=1821021874235285505
- https://devpress.csdn.net/v1/article/detail/140687445
- https://github.com/zan8in/wy876-POC/blob/main/%E5%85%AC%E4%BC%97%E5%8F%B7%E6%97%A0%E9%99%90%E5%9B%9E%E8%B0%83%E7%B3%BB%E7%BB%9F/%E5%85%AC%E4%BC%97%E5%8F%B7%E6%97%A0%E9%99%90%E5%9B%9E%E8%B0%83%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3siteUrl%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2946600.html
