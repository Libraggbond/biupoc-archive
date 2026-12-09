---
title: 脸爱云一脸通智慧管理平台 /SystemMng.ashx operatorRole参数 权限绕过漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: 脸爱云一脸通智慧管理平台
published: '2023-11-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iscSRIp3IPlsaQ4Du9eWZZhuSFaOM11iYK5IP052TFsWw0LVaudd9jYYU-66NbDpVQ_9SSUTkZ4IsGAvIrEiGAvjLiyaFciWpspCgKCREAw8HWmnora4TPthdZWhe3JLRPx10Zb6Ow4ehHFv43bd3jq_4016
references:
- https://cn-sec.com/archives/2386231.html
- https://github.com/AboSteam/POPC/blob/main/%E8%84%B8%E7%88%B1%E4%BA%91%20%E4%B8%80%E8%84%B8%E9%80%9A%E6%99%BA%E6%85%A7%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E6%B7%BB%E5%8A%A0%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2023-6099
- https://cn-sec.com/archives/2228533.html
- https://www.ddpoc.com/DVB-2023-5542.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%84%B8%E7%88%B1%E4%BA%91%E4%B8%80%E8%84%B8%E9%80%9A%E6%99%BA%E6%85%A7%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E8%84%B8%E7%88%B1%E4%BA%91%20%E4%B8%80%E8%84%B8%E9%80%9A%E6%99%BA%E6%85%A7%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E6%B7%BB%E5%8A%A0%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/poc/detail/4273
- https://cve.imfht.com/detail/CVE-2023-6099?lang=en
- https://github.com/yujiangxian/pocwiki/blob/main/%E8%84%B8%E7%88%B1%E4%BA%91/%E8%84%B8%E7%88%B1%E4%BA%91%E4%B8%80%E8%84%B8%E9%80%9A%E6%99%BA%E6%85%A7%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0SystemMng%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E6%B7%BB%E5%8A%A0%E6%BC%8F%E6%B4%9E.md
---

# 脸爱云一脸通智慧管理平台 /SystemMng.ashx operatorRole参数 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iscSRIp3IPlsaQ4Du9eWZZhuSFaOM11iYK5IP052TFsWw0LVaudd9jYYU-66NbDpVQ_9SSUTkZ4IsGAvIrEiGAvjLiyaFciWpspCgKCREAw8HWmnora4TPthdZWhe3JLRPx10Zb6Ow4ehHFv43bd3jq_4016) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：脸爱云一脸通智慧管理平台
- **收录日期**：2023-11-18
- **PoC 状态**：Not yet public

## 描述

Shenzhen Youkate Industrial Facial Love Cloud Payment System是中国深圳市优卡特实业有限公司（Shenzhen Youkate Industrial）公司的一个人脸爱心云支付系统。 Shenzhen Youkate Industrial Facial Love Cloud Payment System 1.0.55.0.0.1及之前版本存在安全漏洞，该漏洞源于文件/SystemMng.ashx参数operatorRole存在权限管理不当问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2386231.html
- https://github.com/AboSteam/POPC/blob/main/%E8%84%B8%E7%88%B1%E4%BA%91%20%E4%B8%80%E8%84%B8%E9%80%9A%E6%99%BA%E6%85%A7%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E6%B7%BB%E5%8A%A0%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2023-6099
- https://cn-sec.com/archives/2228533.html
- https://www.ddpoc.com/DVB-2023-5542.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%84%B8%E7%88%B1%E4%BA%91%E4%B8%80%E8%84%B8%E9%80%9A%E6%99%BA%E6%85%A7%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E8%84%B8%E7%88%B1%E4%BA%91%20%E4%B8%80%E8%84%B8%E9%80%9A%E6%99%BA%E6%85%A7%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E6%B7%BB%E5%8A%A0%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/poc/detail/4273
- https://cve.imfht.com/detail/CVE-2023-6099?lang=en
- https://github.com/yujiangxian/pocwiki/blob/main/%E8%84%B8%E7%88%B1%E4%BA%91/%E8%84%B8%E7%88%B1%E4%BA%91%E4%B8%80%E8%84%B8%E9%80%9A%E6%99%BA%E6%85%A7%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0SystemMng%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E6%B7%BB%E5%8A%A0%E6%BC%8F%E6%B4%9E.md
