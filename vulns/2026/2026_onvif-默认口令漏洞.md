---
title: ONVIF 默认口令漏洞
cve: ''
severity: 中危
type: 两高一弱2025,默认口令
vendor: ''
product: ONVIF
published: '2026-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6UA-lBByVsow4yTYJKfoZCUFJNAdwIvNqtQbRiaxx_ss45wq-5jscN0lGWPQLIvXVj3GbA
references:
- https://zhuanlan.zhihu.com/p/602781413
- https://www.nozominetworks.com/blog/vulnerability-in-dahua-s-onvif-implementation-threatens-ip-camera-security
- https://cn-sec.com/archives/1216492.html
- http://word.baidu.com/view/015663dbca2f0066f5335a8102d276a200296006.html
- https://www.onvif.org/profiles/whitepapers/onvif-recommendations-for-cybersecurity-best-practices-for-ip-based-physical-security-products-ch/
- https://jiwo.org/ken/detail.php?id=2609
- https://cn-sec.com/archives/4045540.html
- https://blog.csdn.net/limb0/article/details/102899722
- https://cn-sec.com/archives/1788421.html
- https://www.cnblogs.com/kalixcn/p/17859536.html
---

# ONVIF 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6UA-lBByVsow4yTYJKfoZCUFJNAdwIvNqtQbRiaxx_ss45wq-5jscN0lGWPQLIvXVj3GbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：两高一弱2025,默认口令
- **影响产品**：ONVIF
- **收录日期**：2026-01-05
- **PoC 状态**：Not yet public

## 描述

ONVIF弱口令漏洞是指在实现ONVIF协议的设备中，用户设置的登录密码强度不足，容易被攻击者猜测或通过暴力破解获取。攻击者利用弱口令登录后，可获取设备控制权，如查看实时画面、篡改设备配置等。该漏洞的产生与用户安全意识不足及设备默认配置有关，部分设备默认使用弱口令，且未对密码强度进行有效限制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/602781413
- https://www.nozominetworks.com/blog/vulnerability-in-dahua-s-onvif-implementation-threatens-ip-camera-security
- https://cn-sec.com/archives/1216492.html
- http://word.baidu.com/view/015663dbca2f0066f5335a8102d276a200296006.html
- https://www.onvif.org/profiles/whitepapers/onvif-recommendations-for-cybersecurity-best-practices-for-ip-based-physical-security-products-ch/
- https://jiwo.org/ken/detail.php?id=2609
- https://cn-sec.com/archives/4045540.html
- https://blog.csdn.net/limb0/article/details/102899722
- https://cn-sec.com/archives/1788421.html
- https://www.cnblogs.com/kalixcn/p/17859536.html
