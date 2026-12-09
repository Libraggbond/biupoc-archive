---
title: Atlassian Jira SMTP 模版注入远程代码执行漏洞
cve: ''
severity: 严重
type: 其他
vendor: atlassian
product: Atlassian Jira
published: '2019-08-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g8VFLpcot6ZmWBSgKltBc0zcwG52Y9BosRK2FMIvMm4ZbHja-ubO6uB9Z4Ubm5p-3fWCyGHQWUZoAAfpDNuj26mQT1UR1umsNA3k-T2cx97JAaI
references:
- https://jira.atlassian.com/browse/JRASERVER-69532
- https://stack.chaitin.com/vuldb/detail/87163fa1-0143-4770-9775-8983877c4edb
- https://blog.nsfocus.net/cve-2019-11581-2/
- https://www.cnblogs.com/kawasaki111/p/11891426.html
- https://blog.csdn.net/m0_64910183/article/details/128042845
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Atlassian%20Jira/%EF%BC%88CVE-2019-11581%EF%BC%89Atlassian%20Jira%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://avd.aliyun.com/detail?id=AVD-02021-0204
- https://cstis.cn/post/c312e340-a60c-7173-85f9-63d1221a78b8
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Atlassian-Jira-%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E-CVE-2019-11581.md
- https://caiqiqi.github.io/2019/11/03/Jira%E6%9C%AA%E6%8E%88%E6%9D%83%E6%9C%8D%E5%8A%A1%E7%AB%AF%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E-CVE-2019-11581/
- https://nsfocusglobal.com/atlassian-jira-unauthorized-template-injection-vulnerability-cve-2019-11581-threat-alert/
- https://www.tenable.com/plugins/nessus/128762
- https://github.com/jas502n/CVE-2019-11581
- https://community.f5.com/kb/technicalarticles/atlassian-jira-contact-administrator-server-side-template-injection-cve-2019-115/282970
---

# Atlassian Jira SMTP 模版注入远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g8VFLpcot6ZmWBSgKltBc0zcwG52Y9BosRK2FMIvMm4ZbHja-ubO6uB9Z4Ubm5p-3fWCyGHQWUZoAAfpDNuj26mQT1UR1umsNA3k-T2cx97JAaI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：Atlassian Jira
- **收录日期**：2019-08-10
- **PoC 状态**：Not yet public

## 描述

Atlassian JIRA Server和Atlassian JIRA Data Center都是澳大利亚Atlassian公司的产品。Atlassian JIRA Server是一套缺陷跟踪管理系统的服务器版本。该系统主要用于对工作中各类问题、缺陷进行跟踪管理。Atlassian JIRA Data Center是Atlassian JIRA的数据中心版本。Jira服务器和数据中心、ContactAdministrators和SendBulkMail操作中存在服务器端模板注入漏洞。攻击者能够在运行有漏洞版本的Jira服务器或数据中心的系统上远程执行代码。从7.6.14之前的4.4.0、7.13.5之前的7.7.0、8.0.3之前的8.0.0、8.1.2之前的8.1.0和8.2.3之前的8.2.0版本，Jira Server和Data Center的所有版本都会受到此漏洞的影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://jira.atlassian.com/browse/JRASERVER-69532
- https://stack.chaitin.com/vuldb/detail/87163fa1-0143-4770-9775-8983877c4edb
- https://blog.nsfocus.net/cve-2019-11581-2/
- https://www.cnblogs.com/kawasaki111/p/11891426.html
- https://blog.csdn.net/m0_64910183/article/details/128042845
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Atlassian%20Jira/%EF%BC%88CVE-2019-11581%EF%BC%89Atlassian%20Jira%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://avd.aliyun.com/detail?id=AVD-02021-0204
- https://cstis.cn/post/c312e340-a60c-7173-85f9-63d1221a78b8
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Atlassian-Jira-%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E-CVE-2019-11581.md
- https://caiqiqi.github.io/2019/11/03/Jira%E6%9C%AA%E6%8E%88%E6%9D%83%E6%9C%8D%E5%8A%A1%E7%AB%AF%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E-CVE-2019-11581/
- https://nsfocusglobal.com/atlassian-jira-unauthorized-template-injection-vulnerability-cve-2019-11581-threat-alert/
- https://www.tenable.com/plugins/nessus/128762
- https://github.com/jas502n/CVE-2019-11581
- https://community.f5.com/kb/technicalarticles/atlassian-jira-contact-administrator-server-side-template-injection-cve-2019-115/282970
