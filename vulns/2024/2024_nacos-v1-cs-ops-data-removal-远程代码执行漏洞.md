---
title: Nacos /v1/cs/ops/data/removal 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: alibaba
product: Nacos
published: '2024-07-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/70k7lk4TnyjryYufeG0EWWgqAXS0xMJLd0r9R_l5iUfdgRKYsTp11LQ7FR50GO4_mHsEseFZ4sm1ZiIMrlVWpIJSF0eYWshspaZ9haNpmloj
references:
- https://github.com/adysec/POC/blob/main/wpoc/Nacos/Nacos%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://nic.yangtzeu.edu.cn/info/1012/1701.htm
- https://cloud.tencent.com/developer/article/2470017
- https://zhuanlan.zhihu.com/p/719081738
- https://www.cnblogs.com/gobybot/p/18306634
- http://smallfox233.github.io/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/Alibaba%20Nacos/Nacos%20removal%20SQL%E6%B3%A8%E5%85%A52024/
- https://blog.takake.com/posts/23196/
- https://rivers.chaitin.cn/blog/cqcu0eh0lnee0vjd59i0
- https://blog.csdn.net/m0_46699477/article/details/140473475
- https://medium.com/@tvvzvpb186/nacos-admin-interface-rce-sqli-to-full-system-compromise-7510a52c14f0
- https://cloud.tencent.com/developer/article/2436667
- https://www.vicarius.io/vsociety/posts/novel-exploit-for-authentication-bypass-in-nacos-alibaba-cve-2021-29442
- https://www.secevery.com/toBugInfo?id=1814225630452162561
- https://cn-sec.com/archives/3081984.html
- https://comate.baidu.com/zh/page/vdet3mux9gm
- https://developer.aliyun.com/ask/682217
---

# Nacos /v1/cs/ops/data/removal 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/70k7lk4TnyjryYufeG0EWWgqAXS0xMJLd0r9R_l5iUfdgRKYsTp11LQ7FR50GO4_mHsEseFZ4sm1ZiIMrlVWpIJSF0eYWshspaZ9haNpmloj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Nacos
- **收录日期**：2024-07-15
- **PoC 状态**：Not yet public

## 描述

Nacos是一个开源的服务发现和配置管理平台，专门为微服务架构设计，用于帮助构建动态服务发现、服务配置管理、服务元数据及流量管理。2024年7月，互联网披露了一个Nacos的漏洞利用。攻击者可利用该漏洞获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/Nacos/Nacos%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://nic.yangtzeu.edu.cn/info/1012/1701.htm
- https://cloud.tencent.com/developer/article/2470017
- https://zhuanlan.zhihu.com/p/719081738
- https://www.cnblogs.com/gobybot/p/18306634
- http://smallfox233.github.io/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/Alibaba%20Nacos/Nacos%20removal%20SQL%E6%B3%A8%E5%85%A52024/
- https://blog.takake.com/posts/23196/
- https://rivers.chaitin.cn/blog/cqcu0eh0lnee0vjd59i0
- https://blog.csdn.net/m0_46699477/article/details/140473475
- https://medium.com/@tvvzvpb186/nacos-admin-interface-rce-sqli-to-full-system-compromise-7510a52c14f0
- https://cloud.tencent.com/developer/article/2436667
- https://www.vicarius.io/vsociety/posts/novel-exploit-for-authentication-bypass-in-nacos-alibaba-cve-2021-29442
- https://www.secevery.com/toBugInfo?id=1814225630452162561
- https://cn-sec.com/archives/3081984.html
- https://comate.baidu.com/zh/page/vdet3mux9gm
- https://developer.aliyun.com/ask/682217
