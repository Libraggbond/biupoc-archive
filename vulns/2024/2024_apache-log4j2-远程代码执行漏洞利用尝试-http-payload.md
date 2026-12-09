---
title: Apache Log4j2 远程代码执行漏洞利用尝试 - HTTP Payload
cve: ''
severity: 高危
type: Code-execution
vendor: apache
product: Apache Log4j2
published: '2024-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OaPNaHtRyouBm6DR-bqftr2nFLG1QaodanH-COyqIY-Rg9rtZ9CwngWSTnqoriAZVsQC_-P0LIXbEe6QPT4xoeNXgdttUazvdPJ-kly21MdE8nljt-ePPlQvHIM
references:
- https://www.cnblogs.com/smileleooo/p/18133903
- https://zhuanlan.zhihu.com/p/443689489
- https://www.anquanke.com/post/id/262986
- https://m.freebuf.com/articles/vuls/370458.html
- https://nic.syuct.edu.cn/info/1106/1664.htm
- https://bbs.kanxue.com/thread-270766-1.htm
- https://stack.chaitin.com/vuldb/detail/fcc63ba8-3aaa-4c64-bff5-98332c3d2f3f
- https://www.tencentcloud.com/zh/document/product/627/47897
- https://ask.csdn.net/questions/8128657
- https://www.secrss.com/articles/37160
- https://github.com/H4ckTh3W0r1d/Apache_Log4j2_RCE
- https://xxwl.ncu.edu.cn/info/1022/4639.htm
- https://note.tonycrane.cc/sec/vulns/log4j/
- https://info.sdju.edu.cn/2021/1210/c6627a91921/page.htm
- https://support.huaweicloud.com/bulletin-mrs/mrs_13_000003.html
- https://nosec.org/m/share/4917.html
- https://yinwc.github.io/2021/12/12/Log4j2%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://xxzx.fafu.edu.cn/_upload/article/files/9c/64/2abb99bb4fe7ac89cb6d9a2869d2/0838496c-1bdb-498f-baf4-2c26ae8f6c0e.pdf
- https://www.aliyun.com/sswb/1054612.html
- https://gitee.com/y_project/RuoYi/issues/I4MW2V?skip_mobile=true
- https://www.antiy.cn/Special/Apache_Log4j2/20211210.html
- https://tttang.com/archive/1378/
- https://www.cmd8.com/post/421.html
- https://etnc.gduf.edu.cn/info/1034/1404.htm
- https://www.fujieace.com/java/apache-log4j2-perseverate.html
- https://wlaqxc.xaut.edu.cn/info/1007/1418.htm
- https://lonelysec.com/%E3%80%90%E6%BC%8F%E6%B4%9E%E9%A0%90%E8%AD%A6%E3%80%91apache-log4j-%E9%81%A0%E7%AB%AF%E7%A8%8B%E5%9F%B7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://developer.aliyun.com/article/888688
- https://www.linkedin.com/posts/oligo-security_log4shell-applicationsecurity-cloudsecurity-activity-7409255197589393410-lRnC
- https://attackerkb.com/topics/in9sPR2Bzt/cve-2021-44228-log4shell
- https://github.com/JoseMariaMicoli/Log4Shell-PoC
- https://www.academia.edu/146240680/Systematic_Reconstruction_of_the_Log4Shell_CVE_2021_44228_Exploit_Chain
---

# Apache Log4j2 远程代码执行漏洞利用尝试 - HTTP Payload

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OaPNaHtRyouBm6DR-bqftr2nFLG1QaodanH-COyqIY-Rg9rtZ9CwngWSTnqoriAZVsQC_-P0LIXbEe6QPT4xoeNXgdttUazvdPJ-kly21MdE8nljt-ePPlQvHIM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Apache Log4j2
- **收录日期**：2024-03-14
- **PoC 状态**：Not yet public

## 描述

Apache log4j2存在远程代码执行漏洞，此漏洞是缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/smileleooo/p/18133903
- https://zhuanlan.zhihu.com/p/443689489
- https://www.anquanke.com/post/id/262986
- https://m.freebuf.com/articles/vuls/370458.html
- https://nic.syuct.edu.cn/info/1106/1664.htm
- https://bbs.kanxue.com/thread-270766-1.htm
- https://stack.chaitin.com/vuldb/detail/fcc63ba8-3aaa-4c64-bff5-98332c3d2f3f
- https://www.tencentcloud.com/zh/document/product/627/47897
- https://ask.csdn.net/questions/8128657
- https://www.secrss.com/articles/37160
- https://github.com/H4ckTh3W0r1d/Apache_Log4j2_RCE
- https://xxwl.ncu.edu.cn/info/1022/4639.htm
- https://note.tonycrane.cc/sec/vulns/log4j/
- https://info.sdju.edu.cn/2021/1210/c6627a91921/page.htm
- https://support.huaweicloud.com/bulletin-mrs/mrs_13_000003.html
- https://nosec.org/m/share/4917.html
- https://yinwc.github.io/2021/12/12/Log4j2%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://xxzx.fafu.edu.cn/_upload/article/files/9c/64/2abb99bb4fe7ac89cb6d9a2869d2/0838496c-1bdb-498f-baf4-2c26ae8f6c0e.pdf
- https://www.aliyun.com/sswb/1054612.html
- https://gitee.com/y_project/RuoYi/issues/I4MW2V?skip_mobile=true
- https://www.antiy.cn/Special/Apache_Log4j2/20211210.html
- https://tttang.com/archive/1378/
- https://www.cmd8.com/post/421.html
- https://etnc.gduf.edu.cn/info/1034/1404.htm
- https://www.fujieace.com/java/apache-log4j2-perseverate.html
- https://wlaqxc.xaut.edu.cn/info/1007/1418.htm
- https://lonelysec.com/%E3%80%90%E6%BC%8F%E6%B4%9E%E9%A0%90%E8%AD%A6%E3%80%91apache-log4j-%E9%81%A0%E7%AB%AF%E7%A8%8B%E5%9F%B7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://developer.aliyun.com/article/888688
- https://www.linkedin.com/posts/oligo-security_log4shell-applicationsecurity-cloudsecurity-activity-7409255197589393410-lRnC
- https://attackerkb.com/topics/in9sPR2Bzt/cve-2021-44228-log4shell
- https://github.com/JoseMariaMicoli/Log4Shell-PoC
- https://www.academia.edu/146240680/Systematic_Reconstruction_of_the_Log4Shell_CVE_2021_44228_Exploit_Chain
