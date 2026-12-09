---
title: CLTPHP upload 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: php
product: PHP
published: '2022-11-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SoJnjVB2kttu2E8Ca19DIv4FYUwb-QVkAZ0nu0tJADiS-Dp2PlayljGkHPdtFkA8c81gw83ffGEb8m2hrQaY-m4
references:
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/CLTPHP/CLTPHP%205.5.3%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://cloud.tencent.com/developer/article/1459265
- https://blog.csdn.net/qq_23936389/article/details/83511337
- https://blog.51cto.com/bypass/6321212
- https://juejin.cn/post/7089276697563906055
- https://geek.csdn.net/65d6b135b8e5f01e1e46624d.html
- https://avd.aliyun.com/detail?id=AVD-2023-30266
- https://cn-sec.com/archives/70521.html
- https://nvd.nist.gov/vuln/detail/CVE-2023-30264
- https://github.com/advisories/GHSA-m6qg-5wwx-278p
- https://www.cnblogs.com/XuyeZi/p/16066920.html
- https://blog.51cto.com/bypass/6321642
- https://www.jasonx.cc/archives/15.html
---

# CLTPHP upload 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SoJnjVB2kttu2E8Ca19DIv4FYUwb-QVkAZ0nu0tJADiS-Dp2PlayljGkHPdtFkA8c81gw83ffGEb8m2hrQaY-m4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：PHP
- **收录日期**：2022-11-25
- **PoC 状态**：Not yet public

## 描述

CLTPHP是基于ThinkPHP5开发，后台采用Layui框架的内容管理系统。CLTPHP 5.5.3版本存在任意文件上传漏洞，攻击者无需任何权限，即可直接上传恶意脚本，控制网站服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/CLTPHP/CLTPHP%205.5.3%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://cloud.tencent.com/developer/article/1459265
- https://blog.csdn.net/qq_23936389/article/details/83511337
- https://blog.51cto.com/bypass/6321212
- https://juejin.cn/post/7089276697563906055
- https://geek.csdn.net/65d6b135b8e5f01e1e46624d.html
- https://avd.aliyun.com/detail?id=AVD-2023-30266
- https://cn-sec.com/archives/70521.html
- https://nvd.nist.gov/vuln/detail/CVE-2023-30264
- https://github.com/advisories/GHSA-m6qg-5wwx-278p
- https://www.cnblogs.com/XuyeZi/p/16066920.html
- https://blog.51cto.com/bypass/6321642
- https://www.jasonx.cc/archives/15.html
