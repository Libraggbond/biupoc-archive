---
title: 多款F5 BIG-IP产品任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: f5
product: F5 BIG-IP
published: '2016-04-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eQ5HA7EJMh1iV0KV3W9zzYPwumRIGMLblGOZessNj6uQdHBThB3lE5gDzLjKEBfg2PPlX41iDTAbE2cyRgkSUFUuWA9tp4M8
references:
- https://cve.imfht.com/detail/CVE-2015-8021
- https://avd.aliyun.com/product?prod=big-ip_wan_optimization_manager
- https://www.hkcert.org/tc/security-bulletin/f5-products-multiple-vulnerabilities_20260515
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/F5%20BIG-IP/%EF%BC%88CVE-2020-5902%EF%BC%89F5%20BIG-IP%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://cloud.tencent.com/developer/article/1850123
- https://my.f5.com/manage/s/article/K000156800
- https://rewterz.com/threat-advisory/multiple-f5-big-ip-products-vulnerabilities-9
---

# 多款F5 BIG-IP产品任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eQ5HA7EJMh1iV0KV3W9zzYPwumRIGMLblGOZessNj6uQdHBThB3lE5gDzLjKEBfg2PPlX41iDTAbE2cyRgkSUFUuWA9tp4M8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：F5 BIG-IP
- **收录日期**：2016-04-12
- **PoC 状态**：Not yet public

## 描述

F5 BIG-IP LTM等都是美国F5公司的产品。LTM是一款本地流量管理器；APM是一套提供安全统一访问关键业务应用和网络的解决方案。 多款F5 BIG-IP产品的Configuration功能中存在不完整黑名单漏洞。远程攻击者可借助uploadImage.php文件利用该漏洞向Web服务器上传任意文件。以下产品及版本受到影响：F5 BIG-IP LTM、Analytics、APM、ASM、GTM、Link Controller、PSM 11.4.1版本至11.4.1 HF5版本，11.3.0版本至11.4.0 HF7版本，11.0.0版本至11.2.1 HF10版本，BIG-IP AAM 11.4.1版本至11.4.1 HF5版本，11.4.0版本至11.4.0 HF7版本，BIG-IP AFM、PEM 11.4.1版本至11.4.1 HF5版本，11.3.0版本至11.4.0 HF7版本，BIG-IP Edge Gateway、WebAccelerator、WOM 11.3.0版本，11.0.0版本至11.2.1 HF10版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2015-8021
- https://avd.aliyun.com/product?prod=big-ip_wan_optimization_manager
- https://www.hkcert.org/tc/security-bulletin/f5-products-multiple-vulnerabilities_20260515
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/F5%20BIG-IP/%EF%BC%88CVE-2020-5902%EF%BC%89F5%20BIG-IP%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://cloud.tencent.com/developer/article/1850123
- https://my.f5.com/manage/s/article/K000156800
- https://rewterz.com/threat-advisory/multiple-f5-big-ip-products-vulnerabilities-9
