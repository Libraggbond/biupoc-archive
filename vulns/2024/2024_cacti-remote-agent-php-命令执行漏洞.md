---
title: Cacti remote_agent.php 命令执行漏洞
cve: ''
severity: 高危
type: ''
vendor: cacti
product: Cacti
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dFfoPoapZHVGG95kn3Ji1U9HkuCrT8US4jCnRzABHUyxvtH_k9l_R3Vo1DZlXjXdj6wyhnb1_REXd3Bxc6XTHe2kinw
references:
- https://avd.aliyun.com/detail?id=AVD-2022-46169
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/Cacti%20remote_agent.php%20%E5%89%8D%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%20CVE-2022-46169.md
- https://xia0le.github.io/posts/cacti%E5%89%8D%E5%8F%B0rce-cve-2022-46169/
- https://www.secrss.com/articles/49767
- https://zhuanlan.zhihu.com/p/590425328
- https://peiqi.wgpsec.org/wiki/webapp/Cacti/Cacti%20remote_agent.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2022-46169.html
- https://www.asiainfo-sec.com/security/notice/detail-6719.html
- https://nic.seu.edu.cn/info/1047/1342.htm
- https://www.h3c.com/cn/d_202302/1782194_30003_0.htm
- https://cert.360.cn/warning/detail?id=3ad298ed076f5033e94d987e490e575d
- https://nvd.nist.gov/vuln/detail/CVE-2022-46169
- https://www.vicarius.io/vsociety/posts/unauthenticated-rce-in-cacti-cve-2022-46169
- https://medium.com/@p00dl3/cve-2022-46169-unauthenticated-remote-code-execution-in-cacti-455d65b9012a
- https://www.venustech.com.cn/new_type/aqtg/20221207/24912.html
- https://stack.chaitin.com/vuldb/detail/27b23777-7e49-4249-8a03-3effae97b048
- https://www.tenablecloud.cn/plugins/nessus/173897
- https://zone.ci/aliyun/ali_highrisk/303668.html
- https://threatprotect.qualys.com/2023/01/19/cacti-unauthenticated-command-injection-vulnerability-cve-2022-46169/
- https://pentest-tools.com/vulnerabilities-exploits/cacti-remote-code-execution_46
- https://www.exploit-db.com/exploits/51166
- https://nucleussec.com/blog/february-16-2023-cisa-kev-breakdown-cve-2022-46169-cacti/
- https://github.com/Cacti/cacti/security/advisories/GHSA-6p93-p743-35gf
- https://github.com/vulhub/vulhub/blob/master/cacti/CVE-2022-46169/README.md
- https://www.sonarsource.com/blog/cacti-unauthenticated-remote-code-execution
- https://github.com/ariyaadinatha/cacti-cve-2022-46169-exploit
---

# Cacti remote_agent.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dFfoPoapZHVGG95kn3Ji1U9HkuCrT8US4jCnRzABHUyxvtH_k9l_R3Vo1DZlXjXdj6wyhnb1_REXd3Bxc6XTHe2kinw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Cacti
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

No description available.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2022-46169
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/Cacti%20remote_agent.php%20%E5%89%8D%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%20CVE-2022-46169.md
- https://xia0le.github.io/posts/cacti%E5%89%8D%E5%8F%B0rce-cve-2022-46169/
- https://www.secrss.com/articles/49767
- https://zhuanlan.zhihu.com/p/590425328
- https://peiqi.wgpsec.org/wiki/webapp/Cacti/Cacti%20remote_agent.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2022-46169.html
- https://www.asiainfo-sec.com/security/notice/detail-6719.html
- https://nic.seu.edu.cn/info/1047/1342.htm
- https://www.h3c.com/cn/d_202302/1782194_30003_0.htm
- https://cert.360.cn/warning/detail?id=3ad298ed076f5033e94d987e490e575d
- https://nvd.nist.gov/vuln/detail/CVE-2022-46169
- https://www.vicarius.io/vsociety/posts/unauthenticated-rce-in-cacti-cve-2022-46169
- https://medium.com/@p00dl3/cve-2022-46169-unauthenticated-remote-code-execution-in-cacti-455d65b9012a
- https://www.venustech.com.cn/new_type/aqtg/20221207/24912.html
- https://stack.chaitin.com/vuldb/detail/27b23777-7e49-4249-8a03-3effae97b048
- https://www.tenablecloud.cn/plugins/nessus/173897
- https://zone.ci/aliyun/ali_highrisk/303668.html
- https://threatprotect.qualys.com/2023/01/19/cacti-unauthenticated-command-injection-vulnerability-cve-2022-46169/
- https://pentest-tools.com/vulnerabilities-exploits/cacti-remote-code-execution_46
- https://www.exploit-db.com/exploits/51166
- https://nucleussec.com/blog/february-16-2023-cisa-kev-breakdown-cve-2022-46169-cacti/
- https://github.com/Cacti/cacti/security/advisories/GHSA-6p93-p743-35gf
- https://github.com/vulhub/vulhub/blob/master/cacti/CVE-2022-46169/README.md
- https://www.sonarsource.com/blog/cacti-unauthenticated-remote-code-execution
- https://github.com/ariyaadinatha/cacti-cve-2022-46169-exploit
