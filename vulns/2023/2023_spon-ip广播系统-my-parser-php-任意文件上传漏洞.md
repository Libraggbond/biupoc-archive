---
title: SPON IP广播系统 my_parser.php 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: SIP广播系统
published: '2023-10-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uQ4AjxREB13Nnff6XUX_LhFmHa2RYvxySP3aXQLpqJ3reZncE0OlK4ZPz4jg61pusBOl35eurVig-Kf-vgfNLyrNRZQAWYxAOVcDCg-C3pC4aO7hig
references:
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Fmy_parser.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://rivers.chaitin.cn/blog/cqq6v8h0lnec5jjugl00
- https://www.ddpoc.com/DVB-2021-2755.html
- https://blog.csdn.net/qq_36618918/article/details/135474953
- https://zhuanlan.zhihu.com/p/690554365
- https://cn-sec.com/archives/3041040.html
- https://github.com/laoa1573/wy876/blob/main/wpoc/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Fmy_parser.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2860403.html
- https://blog.csdn.net/m0_54206202/article/details/137904872
- https://cve.imfht.com/detail/CVE-2024-31680?lang=en
---

# SPON IP广播系统 my_parser.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uQ4AjxREB13Nnff6XUX_LhFmHa2RYvxySP3aXQLpqJ3reZncE0OlK4ZPz4jg61pusBOl35eurVig-Kf-vgfNLyrNRZQAWYxAOVcDCg-C3pC4aO7hig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：SIP广播系统
- **收录日期**：2023-10-11
- **PoC 状态**：Not yet public

## 描述

世邦通信股份有限公司I SPON IP网络对讲广播系统 my_parser.php 存在文件上传漏洞，攻击者可利用该漏洞获取服务器控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20240918/blob/main/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Fmy_parser.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://rivers.chaitin.cn/blog/cqq6v8h0lnec5jjugl00
- https://www.ddpoc.com/DVB-2021-2755.html
- https://blog.csdn.net/qq_36618918/article/details/135474953
- https://zhuanlan.zhihu.com/p/690554365
- https://cn-sec.com/archives/3041040.html
- https://github.com/laoa1573/wy876/blob/main/wpoc/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Fmy_parser.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2860403.html
- https://blog.csdn.net/m0_54206202/article/details/137904872
- https://cve.imfht.com/detail/CVE-2024-31680?lang=en
