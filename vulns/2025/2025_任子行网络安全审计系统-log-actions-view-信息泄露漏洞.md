---
title: 任子行网络安全审计系统 /log/actions/view 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: ''
product: 任子行网络安全审计系统
published: '2025-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3jYDRm7JF40wz5GYKf9-QR2tlIMR2VCWQPK2aptIYZtJEm37JODP2e99pUh8AwePymPxSAeFv8sT3yjPENNQhKTv1Z-9cD3MTy0_Tc40-G8in082FC1F7dw4qXwFviKprzs
references:
- https://security.zone.ci/aliyun/ali_nonvd/245486.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-16904
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BB%BB%E5%AD%90%E8%A1%8C/%E4%BB%BB%E5%AD%90%E8%A1%8C%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E5%AE%A1%E8%AE%A1%E7%B3%BB%E7%BB%9Flog_fw_ips_scan_jsondata%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0102784
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-46698
- http://www.1218.com.cn/index/article/info.html?cate=9&id=1492
- https://cn-sec.com/archives/tag/%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E5%AE%A1%E8%AE%A1%E7%B3%BB%E7%BB%9F
---

# 任子行网络安全审计系统 /log/actions/view 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3jYDRm7JF40wz5GYKf9-QR2tlIMR2VCWQPK2aptIYZtJEm37JODP2e99pUh8AwePymPxSAeFv8sT3yjPENNQhKTv1Z-9cD3MTy0_Tc40-G8in082FC1F7dw4qXwFviKprzs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：任子行网络安全审计系统
- **收录日期**：2025-02-08
- **PoC 状态**：Not yet public

## 描述

敏感信息泄露漏洞是指由于系统或应用程序的安全措施不足，导致敏感信息（如用户数据、系统配置、内部通信等）被未授权的第三方获取。这种漏洞可能由于不当的配置、缺乏访问控制、不安全的数据处理和传输等原因造成。攻击者可能利用泄露的信息进行进一步的攻击，如身份盗窃、欺诈、数据篡改等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.zone.ci/aliyun/ali_nonvd/245486.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-16904
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BB%BB%E5%AD%90%E8%A1%8C/%E4%BB%BB%E5%AD%90%E8%A1%8C%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E5%AE%A1%E8%AE%A1%E7%B3%BB%E7%BB%9Flog_fw_ips_scan_jsondata%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0102784
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-46698
- http://www.1218.com.cn/index/article/info.html?cate=9&id=1492
- https://cn-sec.com/archives/tag/%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E5%AE%A1%E8%AE%A1%E7%B3%BB%E7%BB%9F
