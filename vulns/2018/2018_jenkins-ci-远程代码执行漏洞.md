---
title: Jenkins CI 远程代码执行漏洞
cve: ''
severity: 高危
type: 不安全的反序列化
vendor: jenkins
product: jenkins
published: '2018-01-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zG-j1dz2nfzRL6MKjhuvR0O20RQRbBsdEdOrvXuyfQWvmeqh6gU-c4EyYH5jtLO3XJd0TB5Wx6Qx9NorQSw
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Jenkins-CI-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2017-1000353.md
- https://blog.csdn.net/m0_68045701/article/details/140234794
- https://www.cnblogs.com/jzssuanfa/p/19255187
- https://developer.aliyun.com/article/1226953
- https://zhuanlan.zhihu.com/p/116067599
- https://blog.csdn.net/YouthBelief/article/details/121528843
- https://misakikata.github.io/2020/03/Jenkins%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88%E5%A4%8D%E7%8E%B0/
- https://www.jenkins.io/security/advisory/2024-01-24/
- https://www.upwind.io/feed/jenkins-agents-remote-code-execution-vulnerability-cve-2024-43044
- https://krevetk0.medium.com/jenkins-rce-poc-or-simple-pre-auth-remote-code-execution-on-the-server-d18b868a77cb
- https://www.huntress.com/threat-library/vulnerabilities/cve-2024-23897
- https://www.jenkins.io/security/advisory/2026-03-18/
- https://github.com/gquere/pwn_jenkins
- https://thehackernews.com/2024/01/critical-jenkins-vulnerability-exposes.html
- https://www.exploit-db.com/exploits/46352
---

# Jenkins CI 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zG-j1dz2nfzRL6MKjhuvR0O20RQRbBsdEdOrvXuyfQWvmeqh6gU-c4EyYH5jtLO3XJd0TB5Wx6Qx9NorQSw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：不安全的反序列化
- **影响产品**：jenkins
- **收录日期**：2018-01-30
- **PoC 状态**：Not yet public

## 描述

Jenkins CI 远程代码执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Jenkins-CI-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2017-1000353.md
- https://blog.csdn.net/m0_68045701/article/details/140234794
- https://www.cnblogs.com/jzssuanfa/p/19255187
- https://developer.aliyun.com/article/1226953
- https://zhuanlan.zhihu.com/p/116067599
- https://blog.csdn.net/YouthBelief/article/details/121528843
- https://misakikata.github.io/2020/03/Jenkins%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88%E5%A4%8D%E7%8E%B0/
- https://www.jenkins.io/security/advisory/2024-01-24/
- https://www.upwind.io/feed/jenkins-agents-remote-code-execution-vulnerability-cve-2024-43044
- https://krevetk0.medium.com/jenkins-rce-poc-or-simple-pre-auth-remote-code-execution-on-the-server-d18b868a77cb
- https://www.huntress.com/threat-library/vulnerabilities/cve-2024-23897
- https://www.jenkins.io/security/advisory/2026-03-18/
- https://github.com/gquere/pwn_jenkins
- https://thehackernews.com/2024/01/critical-jenkins-vulnerability-exposes.html
- https://www.exploit-db.com/exploits/46352
