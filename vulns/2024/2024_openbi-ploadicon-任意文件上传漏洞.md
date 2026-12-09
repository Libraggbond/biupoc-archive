---
title: openBI ploadIcon 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: openBI
published: '2024-01-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1_pmcrRqlm-dZ80KOVpWjzlj6-z_MtQRw266LyfaXPpKqPa9tMukah2pCEoxgRVD128W5TRRah2Fqma2rCIDA42qOrU
references:
- https://www.sxxdckj.com/cms/a/openBI-Icon-php-wen-jian-cun-zai-ren-yi-wen-jian-shang-chuan-lou-dong.html
- https://security.zone.ci/aliyun/ali_nvd/360999.html
- https://avd.aliyun.com/detail?id=AVD-2024-1035
- https://vuldb.com/?id.252310
- https://cve.imfht.com/detail/CVE-2024-1035
- https://www.sentinelone.com/vulnerability-database/cve-2024-1035/
- https://vuldb.com/?id.252311
- https://avd.aliyun.com/product?prod=openbi
---

# openBI ploadIcon 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1_pmcrRqlm-dZ80KOVpWjzlj6-z_MtQRw266LyfaXPpKqPa9tMukah2pCEoxgRVD128W5TRRah2Fqma2rCIDA42qOrU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：openBI
- **收录日期**：2024-01-31
- **PoC 状态**：Not yet public

## 描述

openBI是openBI公司的一个大数据可视化解决方案。 openBI 1.0.8 版本存在代码问题漏洞，该漏洞源于 /application/index/controller/Icon.php 文件的 uploadIcon 方法存在不受限制的文件上传问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sxxdckj.com/cms/a/openBI-Icon-php-wen-jian-cun-zai-ren-yi-wen-jian-shang-chuan-lou-dong.html
- https://security.zone.ci/aliyun/ali_nvd/360999.html
- https://avd.aliyun.com/detail?id=AVD-2024-1035
- https://vuldb.com/?id.252310
- https://cve.imfht.com/detail/CVE-2024-1035
- https://www.sentinelone.com/vulnerability-database/cve-2024-1035/
- https://vuldb.com/?id.252311
- https://avd.aliyun.com/product?prod=openbi
