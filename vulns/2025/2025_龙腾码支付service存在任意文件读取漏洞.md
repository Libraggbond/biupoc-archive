---
title: 龙腾码支付service存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: 龙腾码支付
published: '2025-03-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/j_iqvACpD8CKVwXu0alijijyWHHblkPW88qjjnj5Yh8L928agdgdhaPrNv8OciwHCzUSQe3qlul60QAcUUfhsk_M1b5o8PYGzBT1tJc45A
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%BE%99%E8%85%BE%E7%A0%81%E6%94%AF%E4%BB%98/%E9%BE%99%E8%85%BE%E7%A0%81%E6%94%AF%E4%BB%98payservicecurl%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://ddpoc.com/DVB-2025-8925.html
- https://cn-sec.com/archives/4033916.html
- https://blog.csdn.net/2303_77176437/article/details/145515210
- https://github.com/hack007x/veil_poc
- https://www.tutusec.com/1658.html
---

# 龙腾码支付service存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/j_iqvACpD8CKVwXu0alijijyWHHblkPW88qjjnj5Yh8L928agdgdhaPrNv8OciwHCzUSQe3qlul60QAcUUfhsk_M1b5o8PYGzBT1tJc45A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：龙腾码支付
- **收录日期**：2025-03-04
- **PoC 状态**：Not yet public

## 描述

龙腾码支付是一种免签约支付工具，专为个人和企业收款设计。它为支付宝和微信支付的个人账户及企业账号提供即时到账的收款API接口，确保交易的安全性和可靠性。此外，龙腾码支付的费率较低，收款直接进入个人账户，无需经过第三方平台，避免了跑路的风险。目前，龙腾码支付提供了支付插件，支持DZ论坛和织梦等平台的集成。龙腾码支付service存在任意文件读取漏洞，攻击者可以利用此漏洞读取服务器配置文件获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%BE%99%E8%85%BE%E7%A0%81%E6%94%AF%E4%BB%98/%E9%BE%99%E8%85%BE%E7%A0%81%E6%94%AF%E4%BB%98payservicecurl%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://ddpoc.com/DVB-2025-8925.html
- https://cn-sec.com/archives/4033916.html
- https://blog.csdn.net/2303_77176437/article/details/145515210
- https://github.com/hack007x/veil_poc
- https://www.tutusec.com/1658.html
