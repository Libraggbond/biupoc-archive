---
title: D-Link NAS设备 /cgi-bin/sc_mgr.cgi 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: d-link
product: D-Link
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dGuKejjRAi3-qjO4NXxSiXKNDB1mUsXwJswZv1eBCVZfwbvaQren0HUO_9ZAF7S3dqKs8KAgM7fzwFlO2-0RBvFbibDDMIdaGL8cEltPD8I
references:
- https://blog.csdn.net/qq_41904294/article/details/143878595
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/D-Link/D-Link-NAS%E6%8E%A5%E5%8F%A3sc_mgr.cgi%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.wlaqsys.com/archives/11992
- https://cn-sec.com/archives/3419076.html
- https://blog.csdn.net/xc_214/article/details/143885713
- https://www.secevery.com/toBugInfo?id=1857384281372672001
- https://cn-sec.com/archives/3416906.html
- https://pentest-tools.com/vulnerabilities-exploits/d-link-nas-sc-mgrcgi-remote-code-execution_25825
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/dlink/dlink-nas-rce.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2024-10915
---

# D-Link NAS设备 /cgi-bin/sc_mgr.cgi 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dGuKejjRAi3-qjO4NXxSiXKNDB1mUsXwJswZv1eBCVZfwbvaQren0HUO_9ZAF7S3dqKs8KAgM7fzwFlO2-0RBvFbibDDMIdaGL8cEltPD8I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：D-Link
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

D-Link 是中国友讯（D-Link）公司的一款NAS（网络附属存储）设备。D-Link 存在命令注入漏洞，未授权的攻击者可以通过该漏洞进行远程代码执行，从而控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_41904294/article/details/143878595
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/D-Link/D-Link-NAS%E6%8E%A5%E5%8F%A3sc_mgr.cgi%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.wlaqsys.com/archives/11992
- https://cn-sec.com/archives/3419076.html
- https://blog.csdn.net/xc_214/article/details/143885713
- https://www.secevery.com/toBugInfo?id=1857384281372672001
- https://cn-sec.com/archives/3416906.html
- https://pentest-tools.com/vulnerabilities-exploits/d-link-nas-sc-mgrcgi-remote-code-execution_25825
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/dlink/dlink-nas-rce.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2024-10915
