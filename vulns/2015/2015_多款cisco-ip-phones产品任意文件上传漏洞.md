---
title: 多款Cisco IP Phones产品任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: cisco
product: Cisco IP Phones
published: '2015-12-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jjhV8S6ciRlOkAEvTU_mVNVSB3r85qoKohwIWIxVBHRLaj-nssuzKD6usNTZDYECIKXchlfmbNRUKpO6oNWBA1axaLPP6Q9O2JsanTnW
references:
- https://cve.imfht.com/detail/CVE-2015-6403
- https://avd.aliyun.com/detail?id=AVD-2019-1765
- https://www.cisco.com/c/en/us/support/docs/csa/Cisco-SA-20150204-CVE-2015-0604.html
- https://bst.cisco.com/quickview/bug/CSCwn55725
- https://modzero.com/modlog/archives/2019/03/22/multiple_vulnerabilities_in_cisco_ip_phone_7800_and_8800_series_mz-19-01/index.html
- https://securityaffairs.com/82752/security/cisco-ip-phone-8800-flaws.html
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20151209-ipp.html
- https://cve.imfht.com/intel/452049
- https://avd.aliyun.com/product?prod=spa300_firmware&page=-2
---

# 多款Cisco IP Phones产品任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jjhV8S6ciRlOkAEvTU_mVNVSB3r85qoKohwIWIxVBHRLaj-nssuzKD6usNTZDYECIKXchlfmbNRUKpO6oNWBA1axaLPP6Q9O2JsanTnW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Cisco IP Phones
- **收录日期**：2015-12-15
- **PoC 状态**：Not yet public

## 描述

Cisco Small Business SPA30x、SPA50x和SPA51x都是美国思科（Cisco）公司的S系列的IP电话产品。 多款Cisco IP Phones产品的TFTP实现过程中存在安全漏洞，该漏洞源于程序没有正确验证firmware-image文件完整性。本地攻击者可借助shell访问利用该漏洞加载Trojan horse镜像。以下产品受到影响：Cisco SPA30X Series IP Phones，SPA50X Series IP Phones，SPA51X Series IP Phones。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2015-6403
- https://avd.aliyun.com/detail?id=AVD-2019-1765
- https://www.cisco.com/c/en/us/support/docs/csa/Cisco-SA-20150204-CVE-2015-0604.html
- https://bst.cisco.com/quickview/bug/CSCwn55725
- https://modzero.com/modlog/archives/2019/03/22/multiple_vulnerabilities_in_cisco_ip_phone_7800_and_8800_series_mz-19-01/index.html
- https://securityaffairs.com/82752/security/cisco-ip-phone-8800-flaws.html
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20151209-ipp.html
- https://cve.imfht.com/intel/452049
- https://avd.aliyun.com/product?prod=spa300_firmware&page=-2
