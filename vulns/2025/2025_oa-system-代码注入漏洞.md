---
title: oa_system 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: oa_system
published: '2025-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/T28Uxai7rfxE-vx0nfjWVJV4GXylJDDdkxcb2BSJ12UUfxkNBcecEHevClAb0qx4BZM1UkADwg
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-75214
- https://gitee.com/aaluoxiang/oa_system
- https://novysodope.github.io/2020/12/15/44/
- http://myblog.ac.cn/archives/2022-08-10-10-53-26
- https://cve.imfht.com/detail/CVE-2025-1958
- https://avd.aliyun.com/detail?id=AVD-2020-18019
- https://blog.csdn.net/qq_44029310/article/details/125119709
- https://www.cnblogs.com/Gejkdj/p/17007772.html
- https://bbs.huaweicloud.com/blogs/395490
- https://avd.aliyun.com/detail?id=AVD-2021-897232
---

# oa_system 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T28Uxai7rfxE-vx0nfjWVJV4GXylJDDdkxcb2BSJ12UUfxkNBcecEHevClAb0qx4BZM1UkADwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：oa_system
- **收录日期**：2025-04-11
- **PoC 状态**：Not yet public

## 描述

oa_system是hailey个人开发者的一个面向组织的日常运作和管理，员工及管理者使用的应用系统。 oa_system 2025.01.01及之前版本存在代码注入漏洞，该漏洞源于对参数Username的错误操作会导致跨站脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2020-75214
- https://gitee.com/aaluoxiang/oa_system
- https://novysodope.github.io/2020/12/15/44/
- http://myblog.ac.cn/archives/2022-08-10-10-53-26
- https://cve.imfht.com/detail/CVE-2025-1958
- https://avd.aliyun.com/detail?id=AVD-2020-18019
- https://blog.csdn.net/qq_44029310/article/details/125119709
- https://www.cnblogs.com/Gejkdj/p/17007772.html
- https://bbs.huaweicloud.com/blogs/395490
- https://avd.aliyun.com/detail?id=AVD-2021-897232
