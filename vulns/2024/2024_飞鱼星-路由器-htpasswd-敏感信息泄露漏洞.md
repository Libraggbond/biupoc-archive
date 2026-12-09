---
title: 飞鱼星-路由器 htpasswd 敏感信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: 飞鱼星路由器
published: '2024-12-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xk_wizXnnbg-nRjfBHAF2_vhamv-tESCyIkHhq96JDLnSM8Bb5qFMhFad-1DTq5LSb9n5H-LyOr67nFkVmNUmhlULAgPcnKFBerxFJmnX48
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E9%B1%BC%E6%98%9F/%E9%A3%9E%E9%B1%BC%E6%98%9F-%E8%B7%AF%E7%94%B1%E5%99%A8%E5%AD%98%E5%9C%A8%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3509521.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-30064
- https://www.ddpoc.com/DVB-2023-4195.html
- https://cn-sec.com/archives/3521487.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E9%A3%9E%E9%B1%BC%E6%98%9F-%E4%BC%81%E4%B8%9A%E7%BA%A7%E6%99%BA%E8%83%BD%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-35720
- https://rich4rd.cc/2018/11/16/e9-a3-9e-e9-b1-bc-e6-98%9F-e8-b7-af-e7-94-b1-e5-99-a8-e7-a0-b4-e8-a7-a3/
- https://www.tutusec.com/2158.html
---

# 飞鱼星-路由器 htpasswd 敏感信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xk_wizXnnbg-nRjfBHAF2_vhamv-tESCyIkHhq96JDLnSM8Bb5qFMhFad-1DTq5LSb9n5H-LyOr67nFkVmNUmhlULAgPcnKFBerxFJmnX48) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：飞鱼星路由器
- **收录日期**：2024-12-24
- **PoC 状态**：Not yet public

## 描述

敏感信息泄露漏洞是指由于系统或应用程序的安全措施不足，导致敏感信息（如用户数据、系统配置、内部通信等）被未授权的第三方获取。这种漏洞可能由于不当的配置、缺乏访问控制、不安全的数据处理和传输等原因造成。攻击者可能利用泄露的信息进行进一步的攻击，如身份盗窃、欺诈、数据篡改等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E9%B1%BC%E6%98%9F/%E9%A3%9E%E9%B1%BC%E6%98%9F-%E8%B7%AF%E7%94%B1%E5%99%A8%E5%AD%98%E5%9C%A8%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3509521.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-30064
- https://www.ddpoc.com/DVB-2023-4195.html
- https://cn-sec.com/archives/3521487.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E9%A3%9E%E9%B1%BC%E6%98%9F-%E4%BC%81%E4%B8%9A%E7%BA%A7%E6%99%BA%E8%83%BD%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-35720
- https://rich4rd.cc/2018/11/16/e9-a3-9e-e9-b1-bc-e6-98%9F-e8-b7-af-e7-94-b1-e5-99-a8-e7-a0-b4-e8-a7-a3/
- https://www.tutusec.com/2158.html
