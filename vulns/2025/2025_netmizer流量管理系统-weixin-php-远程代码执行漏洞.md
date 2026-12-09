---
title: Netmizer流量管理系统 weixin.php 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: NetMizer流量管理系统
published: '2025-05-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qrhLqqFEqR_zzki28_RuOlu6sWGN_yj_UdTgGef_6jsCXt8qqwghxDvwlcX_5OR7-NHHqiMj84CQAYCiGdQyNWbbb8iFVp8SUoYeUl-Q1XZ_lA1E6MYhP3I
references:
- https://mrxn.net/jswz/netmizer-search-weixin-nodeid-rce.html
- https://mrxn.net/jswz/netmizer-search-weibo-nodeid-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fhostipreport%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2301_81383433/article/details/146515867
- https://github.com/Threekiii/Awesome-POC/blob/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/NetMizer%20%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20cmd.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3725747.html
- https://mrxn.net/tag/rce/page/5
- https://www.saury.net/poc-navigation
- https://www.secevery.com/toBugInfo?id=1917125475761438721
---

# Netmizer流量管理系统 weixin.php 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qrhLqqFEqR_zzki28_RuOlu6sWGN_yj_UdTgGef_6jsCXt8qqwghxDvwlcX_5OR7-NHHqiMj84CQAYCiGdQyNWbbb8iFVp8SUoYeUl-Q1XZ_lA1E6MYhP3I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：NetMizer流量管理系统
- **收录日期**：2025-05-07
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/netmizer-search-weixin-nodeid-rce.html
- https://mrxn.net/jswz/netmizer-search-weibo-nodeid-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fhostipreport%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2301_81383433/article/details/146515867
- https://github.com/Threekiii/Awesome-POC/blob/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/NetMizer%20%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20cmd.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3725747.html
- https://mrxn.net/tag/rce/page/5
- https://www.saury.net/poc-navigation
- https://www.secevery.com/toBugInfo?id=1917125475761438721
