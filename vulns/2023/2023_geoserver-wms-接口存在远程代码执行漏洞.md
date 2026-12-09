---
title: GeoServer wms 接口存在远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: geoserver
product: GeoServer
published: '2023-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_mu3qIhlejqabp4s7GkK3HFBkQAjOaoqdLK07q_yjqK7o5TnXXnm7i3hRqAdwQDbZWZ74fv3k-0ukP-hd4BPic09dkv05xFXaWG0IUI
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/GeoServer/GeoServer%E7%B3%BB%E7%BB%9Fwms%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18212929
- https://cloud.tencent.com/developer/article/2437213
- https://blog.csdn.net/qq_44159028/article/details/143204231
- https://chinese.opswat.com/blog/cve-2024-36401-in-open-source-geoserver-exposes-systems-to-remote-code-execution
- https://cloud.tencent.com/developer/article/2435923
- https://cn-sec.com/archives/2937453.html
- http://www.nic.bjchyedu.cn/xxaq/aqtg/202407/t20240704_103927.html
- https://www.secrss.com/articles/67710
- https://geoserver.org/vulnerability/2024/09/12/cve-2024-36401.html
- https://www.sonicwall.com/blog/geoserver-rce-vulnerability-cve-2024-36401-being-exploited-in-the-wild
- https://nvd.nist.gov/vuln/detail/cve-2024-36401
- https://github.com/Mr-xn/CVE-2024-36401
- https://github.com/amoy6228/CVE-2024-36401_Geoserver_RCE_POC
---

# GeoServer wms 接口存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_mu3qIhlejqabp4s7GkK3HFBkQAjOaoqdLK07q_yjqK7o5TnXXnm7i3hRqAdwQDbZWZ74fv3k-0ukP-hd4BPic09dkv05xFXaWG0IUI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：GeoServer
- **收录日期**：2023-06-13
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/GeoServer/GeoServer%E7%B3%BB%E7%BB%9Fwms%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18212929
- https://cloud.tencent.com/developer/article/2437213
- https://blog.csdn.net/qq_44159028/article/details/143204231
- https://chinese.opswat.com/blog/cve-2024-36401-in-open-source-geoserver-exposes-systems-to-remote-code-execution
- https://cloud.tencent.com/developer/article/2435923
- https://cn-sec.com/archives/2937453.html
- http://www.nic.bjchyedu.cn/xxaq/aqtg/202407/t20240704_103927.html
- https://www.secrss.com/articles/67710
- https://geoserver.org/vulnerability/2024/09/12/cve-2024-36401.html
- https://www.sonicwall.com/blog/geoserver-rce-vulnerability-cve-2024-36401-being-exploited-in-the-wild
- https://nvd.nist.gov/vuln/detail/cve-2024-36401
- https://github.com/Mr-xn/CVE-2024-36401
- https://github.com/amoy6228/CVE-2024-36401_Geoserver_RCE_POC
