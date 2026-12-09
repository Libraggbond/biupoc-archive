---
title: appRain CMF ‘uploadify.php’ 任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: appRain CMF
published: '2012-10-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/19aCdCK5a223UOlhLzMV6jAEAhO4m-W9SbF0IXGeNYuh9GT0W5qc96GLWhJgkAWTJVoOhXOhP3IY7EAt3goEQ_1XATmgZa1ehZswwHeNMDPjSOg
references:
- http://www.linuxidc.com/Linux/2012-10/72361.htm
- http://www.zixuephp.com/wzht/webanquan/20150417_32898.html
- https://www.rapid7.com/db/modules/exploit/multi/http/apprain_upload_exec/
- https://www.exploit-db.com/exploits/18392
- https://karmainsecurity.com/vuln-77
- https://nvd.nist.gov/vuln/detail/CVE-2012-1153
- https://www.exploit-db.com/exploits/18922
- https://pentest-tools.com/vulnerabilities-exploits/apprain-cmf-uploadifyphp-remote-arbitrary-file-upload-vulnerability_8577
- https://exchange.xforce.ibmcloud.com/vulnerabilities/72466
- https://seclists.org/oss-sec/2012/q1/600
---

# appRain CMF ‘uploadify.php’ 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/19aCdCK5a223UOlhLzMV6jAEAhO4m-W9SbF0IXGeNYuh9GT0W5qc96GLWhJgkAWTJVoOhXOhP3IY7EAt3goEQ_1XATmgZa1ehZswwHeNMDPjSOg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：appRain CMF
- **收录日期**：2012-10-07
- **PoC 状态**：Not yet public

## 描述

appRain CMF 0.1.5和之前版本中的addons/uploadify/uploadify.php中存在任意文件上传漏洞，该漏洞源于应用程序对用户提供的输入未经充分过滤。攻击者可利用该漏洞上传任意文件到受影响服务器，这可能导致在受影响应用程序上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://www.linuxidc.com/Linux/2012-10/72361.htm
- http://www.zixuephp.com/wzht/webanquan/20150417_32898.html
- https://www.rapid7.com/db/modules/exploit/multi/http/apprain_upload_exec/
- https://www.exploit-db.com/exploits/18392
- https://karmainsecurity.com/vuln-77
- https://nvd.nist.gov/vuln/detail/CVE-2012-1153
- https://www.exploit-db.com/exploits/18922
- https://pentest-tools.com/vulnerabilities-exploits/apprain-cmf-uploadifyphp-remote-arbitrary-file-upload-vulnerability_8577
- https://exchange.xforce.ibmcloud.com/vulnerabilities/72466
- https://seclists.org/oss-sec/2012/q1/600
