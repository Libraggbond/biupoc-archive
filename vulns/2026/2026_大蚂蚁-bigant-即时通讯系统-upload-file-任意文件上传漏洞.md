---
title: 大蚂蚁 (BigAnt) 即时通讯系统 upload_file 任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: ''
product: 大蚂蚁BigAnt即时通讯系统
published: '2026-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ko9rcJ0nhErgJjcpU_9AWpWwssrsWzqiRbvmnbWBgTnnLdWnnkaERFfSlKeB9nUqsZwe-n5sPdSmEE2zQnUX0nD3USxxxfty5iy-dDBo7NuCCYytYnUsu-GB4JihJc8frXXSvoI
references:
- https://mrxn.net/jswz/bigant-upload_file-rce.html
- https://cn-sec.com/archives/5018132.html
- https://www.gsdzj.gov.cn/info/1033/12199.htm
- https://avd.aliyun.com/detail?id=AVD-2012-6274
- https://mrxn.net/jswz/bigant-dispersedOrg-upload_file-rce.html
- https://www.exploit-db.com/exploits/24528
- https://vulncheck.com/blog/bigant-cve-2025-0364
- https://avd.aliyun.com/detail?id=AVD-2021-899276
- https://www.cvedetails.com/cve/CVE-2012-6274/
- https://cn-sec.com/archives/4983996.html
---

# 大蚂蚁 (BigAnt) 即时通讯系统 upload_file 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ko9rcJ0nhErgJjcpU_9AWpWwssrsWzqiRbvmnbWBgTnnLdWnnkaERFfSlKeB9nUqsZwe-n5sPdSmEE2zQnUX0nD3USxxxfty5iy-dDBo7NuCCYytYnUsu-GB4JihJc8frXXSvoI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：大蚂蚁BigAnt即时通讯系统
- **收录日期**：2026-02-09
- **PoC 状态**：Not yet public

## 描述

BigAnt的 upload_file 接口存在文件上传漏洞，攻击者可以通过上传特制的 PHP文件，执行恶意代码，实现服务器的远程控制，可能导致敏感信息泄露、数据篡改等危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/bigant-upload_file-rce.html
- https://cn-sec.com/archives/5018132.html
- https://www.gsdzj.gov.cn/info/1033/12199.htm
- https://avd.aliyun.com/detail?id=AVD-2012-6274
- https://mrxn.net/jswz/bigant-dispersedOrg-upload_file-rce.html
- https://www.exploit-db.com/exploits/24528
- https://vulncheck.com/blog/bigant-cve-2025-0364
- https://avd.aliyun.com/detail?id=AVD-2021-899276
- https://www.cvedetails.com/cve/CVE-2012-6274/
- https://cn-sec.com/archives/4983996.html
