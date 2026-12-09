---
title: WebSphere 反序列化漏洞
cve: ''
severity: 高危
type: 不安全的反序列化
vendor: ''
product: sterling_b2b_integrator
published: '2016-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KEsj82sIsguUoj1PD5SBF0Wjw_gbiusuvza7U4azHrdeNqRYd9dlBUCfpsTZ2AbvolBO8gQ
references:
- https://www.anquanke.com/post/id/214346
- https://blog.csdn.net/weixin_29243063/article/details/157497693
- https://www.cnblogs.com/supdon/p/14511452.html
- https://www.secrss.com/articles/24353
- https://avd.aliyun.com/detail?id=AVD-2015-7450
- https://www.tenablecloud.cn/plugins/nessus/87171
- https://hu3sky.github.io/2020/10/19/CVE-2020-4643%EF%BC%9AWebSphere%20XXE%20%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%E4%BB%A5%E5%8F%8A%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%85%A5%E5%8F%A3%E6%8C%96%E6%8E%98/
- https://nosec.org/m/share/4541.html
- https://stack.chaitin.com/vuldb/detail/de80aada-9eaf-4929-8d1e-3dd46773e9a9
- https://comate.baidu.com/zh/page/exxw154s6yz
- https://qkl.seebug.org/vuldb/ssvid-89727
- https://zhuanlan.zhihu.com/p/719072722
- https://cert.360.cn/report/detail?id=3d016bdef66b8e29936f8cb364f265c8
- https://juejin.cn/post/7173287202015674405
- https://cloud.tencent.com/developer/article/1708174
- https://www.gxust.edu.cn/gxkjdxhywzywz/info/1214/3413.htm
- https://blog.nsfocus.net/websphere-cve-2020-4450-0605/
- https://www.sohu.com/a/909738096_121124359
- https://www.secpulse.com/archives/138165.html
- https://zhzhdoai.github.io/2020/08/15/WebSphere-IIOP%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96-CVE-2020-4450/
- https://www.acunetix.com/vulnerabilities/web/ibm-websphere-rce-java-deserialization-vulnerability/
- https://www.tenable.com/plugins/nessus/87171
- https://www.sentinelone.com/vulnerability-database/cve-2025-36038/
- https://www.rapid7.com/db/modules/exploit/windows/misc/ibm_websphere_java_deserialize/
- https://foxglovesecurity.com/2015/11/06/what-do-weblogic-websphere-jboss-jenkins-opennms-and-your-application-have-in-common-this-vulnerability/
- https://www.thezdi.com/blog/2020/9/29/exploiting-other-remote-protocols-in-ibm-websphere
- https://github.com/Coalfire-Research/java-deserialization-exploits/blob/main/WebSphere/websphere_rce.py
- https://www.exploit-db.com/exploits/41613
- https://www.thezdi.com/blog/2020/7/20/abusing-java-remote-protocols-in-ibm-websphere
---

# WebSphere 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KEsj82sIsguUoj1PD5SBF0Wjw_gbiusuvza7U4azHrdeNqRYd9dlBUCfpsTZ2AbvolBO8gQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：不安全的反序列化
- **影响产品**：sterling_b2b_integrator
- **收录日期**：2016-01-03
- **PoC 状态**：Not yet public

## 描述

WebSphere 反序列化漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.anquanke.com/post/id/214346
- https://blog.csdn.net/weixin_29243063/article/details/157497693
- https://www.cnblogs.com/supdon/p/14511452.html
- https://www.secrss.com/articles/24353
- https://avd.aliyun.com/detail?id=AVD-2015-7450
- https://www.tenablecloud.cn/plugins/nessus/87171
- https://hu3sky.github.io/2020/10/19/CVE-2020-4643%EF%BC%9AWebSphere%20XXE%20%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%E4%BB%A5%E5%8F%8A%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%85%A5%E5%8F%A3%E6%8C%96%E6%8E%98/
- https://nosec.org/m/share/4541.html
- https://stack.chaitin.com/vuldb/detail/de80aada-9eaf-4929-8d1e-3dd46773e9a9
- https://comate.baidu.com/zh/page/exxw154s6yz
- https://qkl.seebug.org/vuldb/ssvid-89727
- https://zhuanlan.zhihu.com/p/719072722
- https://cert.360.cn/report/detail?id=3d016bdef66b8e29936f8cb364f265c8
- https://juejin.cn/post/7173287202015674405
- https://cloud.tencent.com/developer/article/1708174
- https://www.gxust.edu.cn/gxkjdxhywzywz/info/1214/3413.htm
- https://blog.nsfocus.net/websphere-cve-2020-4450-0605/
- https://www.sohu.com/a/909738096_121124359
- https://www.secpulse.com/archives/138165.html
- https://zhzhdoai.github.io/2020/08/15/WebSphere-IIOP%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96-CVE-2020-4450/
- https://www.acunetix.com/vulnerabilities/web/ibm-websphere-rce-java-deserialization-vulnerability/
- https://www.tenable.com/plugins/nessus/87171
- https://www.sentinelone.com/vulnerability-database/cve-2025-36038/
- https://www.rapid7.com/db/modules/exploit/windows/misc/ibm_websphere_java_deserialize/
- https://foxglovesecurity.com/2015/11/06/what-do-weblogic-websphere-jboss-jenkins-opennms-and-your-application-have-in-common-this-vulnerability/
- https://www.thezdi.com/blog/2020/9/29/exploiting-other-remote-protocols-in-ibm-websphere
- https://github.com/Coalfire-Research/java-deserialization-exploits/blob/main/WebSphere/websphere_rce.py
- https://www.exploit-db.com/exploits/41613
- https://www.thezdi.com/blog/2020/7/20/abusing-java-remote-protocols-in-ibm-websphere
