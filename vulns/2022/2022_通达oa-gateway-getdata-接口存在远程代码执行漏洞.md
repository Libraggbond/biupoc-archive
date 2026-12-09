---
title: 通达OA /gateway/getdata 接口存在远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: tongda2000
product: Tongda OA
published: '2022-11-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ex3ttTmAVc0YMsyYln7rvRz5f1X13-WkDrzEypCRm415L6rn54QiiaEqvflR7sXdvGv2_toujiXiz1-cp7uOM9Oytsta5opfnAxoy6msaeRKrEqoqhYuuMs
references:
- https://cn-sec.com/archives/1791616.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%80%9A%E8%BE%BEOA-v11.9-getdata-%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20v11.9%20getdata%20%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- http://www.duoweizhe.com/?post=16
- https://blog.csdn.net/qq_44877321/article/details/129021869
- https://cloud.tencent.com/developer/article/2200049
- https://cn-sec.com/archives/1483236.html
- https://github.com/RCEraser/cve/blob/main/tongda.md
- https://nvd.nist.gov/vuln/detail/CVE-2023-2738
---

# 通达OA /gateway/getdata 接口存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ex3ttTmAVc0YMsyYln7rvRz5f1X13-WkDrzEypCRm415L6rn54QiiaEqvflR7sXdvGv2_toujiXiz1-cp7uOM9Oytsta5opfnAxoy6msaeRKrEqoqhYuuMs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Tongda OA
- **收录日期**：2022-11-17
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/1791616.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%80%9A%E8%BE%BEOA-v11.9-getdata-%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20v11.9%20getdata%20%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- http://www.duoweizhe.com/?post=16
- https://blog.csdn.net/qq_44877321/article/details/129021869
- https://cloud.tencent.com/developer/article/2200049
- https://cn-sec.com/archives/1483236.html
- https://github.com/RCEraser/cve/blob/main/tongda.md
- https://nvd.nist.gov/vuln/detail/CVE-2023-2738
