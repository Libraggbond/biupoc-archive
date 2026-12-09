---
title: OpenSSL x.509 电子邮件地址缓冲区溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: ''
product: ssl
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B2MUYyRdH7Cpr6C_R5ivaK_xIJM6kX79ftztkCOb1bZjGft2mZqkbf8TO9fBw8trrnt0sb_w4qqqZxNcQ8lzJw3BcH7khPDOkV3B9aE9fXk
references:
- https://isecurity.huawei.com/sec/web/viewAlert.do?id=2432
- https://support.workiva.com/hc/zh-cn/articles/10562419202452-OpenSSL-3-x-%E7%89%88%E6%9C%AC%E6%BC%8F%E6%B4%9E
- https://nic.cczu.edu.cn/2022/1108/c11758a310323/page.htm
- https://blog.nsfocus.net/openssl/
- https://60cloud.cn/announce-details.html?id=9
- https://blog.csdn.net/zz_tech/article/details/127726162
- https://www.zzwa.org.cn/4736/
- https://cert.360.cn/warning/detail?id=42ff1f09a5dafd10d59225d07544d8d6
- https://nic.zjtu.edu.cn/content/aqjs/202211/2104.html
- https://cloud.zrbp.cn/announce-details.html?id=9
- https://www.tenablecloud.cn/plugins/nessus/166773
- https://www.qnap.com.cn/zh-cn/security-advisory/qsa-22-25
- https://www.moxa.com.cn/support/product-support/security-advisory/moxa-response-regarding-the-openssl-x-509-email-address-4-byte-buffer-overflow-vulnerability-cve-2022-3602
- https://it.shanghaitech.edu.cn/2022/1116/c8406a984829/page.htm
- https://www.synology.cn/zh-cn/security/advisory/Synology_SA_22_21
---

# OpenSSL x.509 电子邮件地址缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B2MUYyRdH7Cpr6C_R5ivaK_xIJM6kX79ftztkCOb1bZjGft2mZqkbf8TO9fBw8trrnt0sb_w4qqqZxNcQ8lzJw3BcH7khPDOkV3B9aE9fXk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：ssl
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

OpenSSL X.509 证书验证过程中存在缓冲区溢出漏洞，此漏洞是由于应用程序对证书校验不充分导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://isecurity.huawei.com/sec/web/viewAlert.do?id=2432
- https://support.workiva.com/hc/zh-cn/articles/10562419202452-OpenSSL-3-x-%E7%89%88%E6%9C%AC%E6%BC%8F%E6%B4%9E
- https://nic.cczu.edu.cn/2022/1108/c11758a310323/page.htm
- https://blog.nsfocus.net/openssl/
- https://60cloud.cn/announce-details.html?id=9
- https://blog.csdn.net/zz_tech/article/details/127726162
- https://www.zzwa.org.cn/4736/
- https://cert.360.cn/warning/detail?id=42ff1f09a5dafd10d59225d07544d8d6
- https://nic.zjtu.edu.cn/content/aqjs/202211/2104.html
- https://cloud.zrbp.cn/announce-details.html?id=9
- https://www.tenablecloud.cn/plugins/nessus/166773
- https://www.qnap.com.cn/zh-cn/security-advisory/qsa-22-25
- https://www.moxa.com.cn/support/product-support/security-advisory/moxa-response-regarding-the-openssl-x-509-email-address-4-byte-buffer-overflow-vulnerability-cve-2022-3602
- https://it.shanghaitech.edu.cn/2022/1116/c8406a984829/page.htm
- https://www.synology.cn/zh-cn/security/advisory/Synology_SA_22_21
