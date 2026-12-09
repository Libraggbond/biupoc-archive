---
title: 锐捷Ruijie-UAC /view/vpn/autovpn/online_check.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行,两高一弱2025
vendor: 锐捷
product: 锐捷RuijieUAC
published: '2025-07-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5WLDaA99-56Mvf16mHZB2642ZCRBQb7Bbf5XylFHe4KoHoZ099Xh0p9NrVIh2CxJbJomidjlB5sLmj6OFPk3f1bcNSmeR4wSiIYAqSdBGcJqP6hztjb2VQTz6wj3KQ
references:
- https://blog.csdn.net/weixin_43977052/article/details/136502236
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/RG-UAC%E9%94%90%E6%8D%B7%E7%BB%9F%E4%B8%80%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E4%B8%8E%E5%AE%A1%E8%AE%A1%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://nvd.nist.gov/vuln/detail/CVE-2024-5339
- https://avd.aliyun.com/detail?id=AVD-2024-5338
- https://vuldb.com/?id.266245
- https://cn-sec.com/archives/2546074.html
- https://blog.csdn.net/qq_36618918/article/details/136471928
- https://github.com/zan8in/wy876-POC/blob/main/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7RG-UAC%E7%BB%9F%E4%B8%80%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E5%AE%A1%E8%AE%A1%E7%B3%BB%E7%BB%9Fonline.php%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C.md
---

# 锐捷Ruijie-UAC /view/vpn/autovpn/online_check.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5WLDaA99-56Mvf16mHZB2642ZCRBQb7Bbf5XylFHe4KoHoZ099Xh0p9NrVIh2CxJbJomidjlB5sLmj6OFPk3f1bcNSmeR4wSiIYAqSdBGcJqP6hztjb2VQTz6wj3KQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,两高一弱2025
- **影响产品**：锐捷RuijieUAC
- **收录日期**：2025-07-21
- **PoC 状态**：Not yet public

## 描述

锐捷Ruijie-UAC 是一款广泛应用于企业网络安全管理的统一认证控制系统。该平台的 /view/vpn/autovpn/online_check.php 接口存在命令执行漏洞，攻击者可以通过特定的请求在目标服务器上执行任意命令，可能导致服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/weixin_43977052/article/details/136502236
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/RG-UAC%E9%94%90%E6%8D%B7%E7%BB%9F%E4%B8%80%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E4%B8%8E%E5%AE%A1%E8%AE%A1%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://nvd.nist.gov/vuln/detail/CVE-2024-5339
- https://avd.aliyun.com/detail?id=AVD-2024-5338
- https://vuldb.com/?id.266245
- https://cn-sec.com/archives/2546074.html
- https://blog.csdn.net/qq_36618918/article/details/136471928
- https://github.com/zan8in/wy876-POC/blob/main/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7RG-UAC%E7%BB%9F%E4%B8%80%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E5%AE%A1%E8%AE%A1%E7%B3%BB%E7%BB%9Fonline.php%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C.md
