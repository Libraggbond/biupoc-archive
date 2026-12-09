---
title: 龙腾码支付 /pay/service/curl 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 龙腾码支付
published: '2025-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nK_OYzWG3hPK5He1ovs_-Z_UTTzObzU_fw7_cEAIia4bwIjXtmoj1a_Pd7H7yN-GvCxNfvui6ME5DVzTrP4lip547Z1VpxU7R7pvOGiAxg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%BE%99%E8%85%BE%E7%A0%81%E6%94%AF%E4%BB%98/%E9%BE%99%E8%85%BE%E7%A0%81%E6%94%AF%E4%BB%98payservicecurl%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://cn-sec.com/archives/4033916.html
- https://ddpoc.com/DVB-2025-8925.html
- https://www.tutusec.com/1658.html
---

# 龙腾码支付 /pay/service/curl 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nK_OYzWG3hPK5He1ovs_-Z_UTTzObzU_fw7_cEAIia4bwIjXtmoj1a_Pd7H7yN-GvCxNfvui6ME5DVzTrP4lip547Z1VpxU7R7pvOGiAxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：龙腾码支付
- **收录日期**：2025-03-07
- **PoC 状态**：Not yet public

## 描述

龙腾码支付是一种免签约支付工具，专为个人和企业收款设计。它为支付宝和微信支付的个人账户及企业账号提供即时到账的收款API接口，确保交易的安全性和可靠性。service存在任意文件读取漏洞，使攻击者能够未经授权地访问服务器上的任意文件，可能导致敏感信息的泄露、数据的篡改，甚至引发其他严重的安全问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%BE%99%E8%85%BE%E7%A0%81%E6%94%AF%E4%BB%98/%E9%BE%99%E8%85%BE%E7%A0%81%E6%94%AF%E4%BB%98payservicecurl%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://cn-sec.com/archives/4033916.html
- https://ddpoc.com/DVB-2025-8925.html
- https://www.tutusec.com/1658.html
