---
title: 畅捷通T+ ME_MemberIntegral_IntegralAdjust 存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 畅捷通T+
published: '2025-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F4QFpe1mgMJ23KJmIPGo01XHnhR7eMRaiaD-ibMygyMixb3s_olAg7c1wBsbuNPUpZb94nM_VRwNqu0dIugXbpupCNVLxmUbHWopyLL2IzL07piwlXutsvw
references:
- https://ddpoc.com/DVB-2025-10106.html
- https://idocdown.com/app/articles/blogs/detail/11952
- https://www.secrss.com/articles/55576
- https://blog.nsfocus.net/t-sql/
- https://zhuanlan.zhihu.com/p/647590979
- https://www.lmboke.com/archives/chang-jie-tong-t-rratablecontroller-ufida.t.di.uip.ashx-fan-xu-lie-hua-rcelou-dong
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%94%A8%E5%8F%8B-%E7%95%85%E6%8D%B7%E9%80%9AT+-GetStoreWarehouseByStore-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/uein/p/17552390.html
- https://buaq.net/go-170239.html
- https://cn-sec.com/archives/1850005.html
---

# 畅捷通T+ ME_MemberIntegral_IntegralAdjust 存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F4QFpe1mgMJ23KJmIPGo01XHnhR7eMRaiaD-ibMygyMixb3s_olAg7c1wBsbuNPUpZb94nM_VRwNqu0dIugXbpupCNVLxmUbHWopyLL2IzL07piwlXutsvw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：畅捷通T+
- **收录日期**：2025-09-01
- **PoC 状态**：Not yet public

## 描述

畅捷通T+ ME_MemberIntegral_IntegralAdjust 存在反序列化漏洞。攻击者可以利用该漏洞执行任意命令，进而控制整个服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10106.html
- https://idocdown.com/app/articles/blogs/detail/11952
- https://www.secrss.com/articles/55576
- https://blog.nsfocus.net/t-sql/
- https://zhuanlan.zhihu.com/p/647590979
- https://www.lmboke.com/archives/chang-jie-tong-t-rratablecontroller-ufida.t.di.uip.ashx-fan-xu-lie-hua-rcelou-dong
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%94%A8%E5%8F%8B-%E7%95%85%E6%8D%B7%E9%80%9AT+-GetStoreWarehouseByStore-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/uein/p/17552390.html
- https://buaq.net/go-170239.html
- https://cn-sec.com/archives/1850005.html
