---
title: 锐捷校园网自助服务系统 /login_judge.jsf 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 锐捷
product: 锐捷校园网自助服务系统
published: '2024-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Pp62YYH2wUNFCxECeLU0sSqTVq0HDnbdz5J2TIljoRtof3-gSZtOMwiriCQVMIBtG1ynpmPFpHQBI7a8ZQ1GyT-AzutR38XfA3H9l6AAQkBMBSr4QB1XDJPi865z4LJT
references:
- https://github.com/hackoadmin/POC2/blob/main/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E6%A0%A1%E5%9B%AD%E7%BD%91%E8%87%AA%E5%8A%A9%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9Flogin_judge.jsf%E4%BB%BB%E6%84%8F%E6%96%87%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E(XVE-2024-2116).md
- https://peiqi.wgpsec.org/wiki/iot/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%20%E6%A0%A1%E5%9B%AD%E7%BD%91%E8%87%AA%E5%8A%A9%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9F%20login_judge.jsf%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E9%94%90%E6%8D%B7-%E6%A0%A1%E5%9B%AD%E7%BD%91%E8%87%AA%E5%8A%A9%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9F-login_judge.jsf-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145830071
- https://cn-sec.com/archives/2844686.html
- https://www.ddpoc.com/DVB-2023-5202.html
- https://cn.t00ls.com/articles-44366.html
---

# 锐捷校园网自助服务系统 /login_judge.jsf 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Pp62YYH2wUNFCxECeLU0sSqTVq0HDnbdz5J2TIljoRtof3-gSZtOMwiriCQVMIBtG1ynpmPFpHQBI7a8ZQ1GyT-AzutR38XfA3H9l6AAQkBMBSr4QB1XDJPi865z4LJT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：锐捷校园网自助服务系统
- **收录日期**：2024-10-25
- **PoC 状态**：Not yet public

## 描述

锐捷自助服务校园网系统是一款用于管理校园网网络的软件。锐捷校园网自助服务系统 login_judge.jsf 文件中存在任意文件读取漏洞。该漏洞允许未经授权的攻击者通过特定的请求读取服务器上的任意文件，而这些文件可能包含敏感信息，例如系统配置文件、数据库凭证、日志文件等其他文件，企业内部的机密数据、客户信息以及其他隐私数据都面临着泄露的风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/hackoadmin/POC2/blob/main/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E6%A0%A1%E5%9B%AD%E7%BD%91%E8%87%AA%E5%8A%A9%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9Flogin_judge.jsf%E4%BB%BB%E6%84%8F%E6%96%87%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E(XVE-2024-2116).md
- https://peiqi.wgpsec.org/wiki/iot/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%20%E6%A0%A1%E5%9B%AD%E7%BD%91%E8%87%AA%E5%8A%A9%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9F%20login_judge.jsf%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E9%94%90%E6%8D%B7-%E6%A0%A1%E5%9B%AD%E7%BD%91%E8%87%AA%E5%8A%A9%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9F-login_judge.jsf-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145830071
- https://cn-sec.com/archives/2844686.html
- https://www.ddpoc.com/DVB-2023-5202.html
- https://cn.t00ls.com/articles-44366.html
