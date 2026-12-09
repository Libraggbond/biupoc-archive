---
title: FastAdmin 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: fastadmin
product: FastAdmin
published: '2024-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WpC9bTeitWMOVPUWpsErB3zi6grHJtmqUJPLUEIiYyMIDGV_STnoaWbevYA5xLM1yqDhOZolTsCqyexEGQ
references:
- https://github.com/tzwlhack/Vulnerability/blob/main/FastAdmin%20%E6%A1%86%E6%9E%B6%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/framework/FastAdmin-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1867500935066730497
- https://www.huaweicloud.com/notice/2018/20200923111756656.html
- https://avd.aliyun.com/detail?id=AVD-2020-11110001
- https://nosec.org/m/share/4713.html
- https://cloud.tencent.com/developer/article/2304655
- https://cnpanda.net/codeaudit/777.html
- https://www.fastadmin.net/security.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-37445
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/06-%E4%B8%AD%E9%97%B4%E4%BB%B6%E6%A1%86%E6%9E%B6%E6%BC%8F%E6%B4%9E/fastadmin/fastadmin%E6%9C%80%E6%96%B0%E7%89%88%E5%89%8D%E5%8F%B0getshell/
- https://aqzt.com/12058.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-7928
- https://www.sonicwall.com/blog/cve-2024-7928-fastadmin-unauthenticated-path-traversal-vulnerability
---

# FastAdmin 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WpC9bTeitWMOVPUWpsErB3zi6grHJtmqUJPLUEIiYyMIDGV_STnoaWbevYA5xLM1yqDhOZolTsCqyexEGQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：FastAdmin
- **收录日期**：2024-12-13
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/tzwlhack/Vulnerability/blob/main/FastAdmin%20%E6%A1%86%E6%9E%B6%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/framework/FastAdmin-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1867500935066730497
- https://www.huaweicloud.com/notice/2018/20200923111756656.html
- https://avd.aliyun.com/detail?id=AVD-2020-11110001
- https://nosec.org/m/share/4713.html
- https://cloud.tencent.com/developer/article/2304655
- https://cnpanda.net/codeaudit/777.html
- https://www.fastadmin.net/security.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-37445
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/06-%E4%B8%AD%E9%97%B4%E4%BB%B6%E6%A1%86%E6%9E%B6%E6%BC%8F%E6%B4%9E/fastadmin/fastadmin%E6%9C%80%E6%96%B0%E7%89%88%E5%89%8D%E5%8F%B0getshell/
- https://aqzt.com/12058.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-7928
- https://www.sonicwall.com/blog/cve-2024-7928-fastadmin-unauthenticated-path-traversal-vulnerability
