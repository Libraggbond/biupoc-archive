---
title: 'china-telecom-f460-gateway-rce: 电信天翼网关 F460 web_shell_cmd.gch 远程命令执行漏洞'
cve: ''
severity: 高危
type: ''
vendor: ''
product: China Telecom F460 Gateway
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/china-telecom-f460-gateway-rce.yaml
biupoc_url: https://poc.biu.life/ti/HQU9pwFukr_VXgiIkWkYShx8WbdByXbrZAZF-R7LBNnjVsQnLQkWDPxaHoueIhxkJ6CU7tPRmrqZX-K-e_bJs6o5AlDXkj86NkFK9WfK7x87s5kQZ8GSqBqzthpT_OuvX3p_NV0NtGnEEh6cX91sb7QCzkF_uGcxppIaZog
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E7%94%B5%E4%BF%A1-%E5%A4%A9%E7%BF%BC%E7%BD%91%E5%85%B3F460-web_shell_cmd.gch-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.hackjie.com/docs/3239.html
- https://www.ddpoc.com/DVB-2021-2576.html
- https://nvd.nist.gov/vuln/detail/cve-2014-2321
- https://www.tenable.com/plugins/nessus/73104
- https://www.kb.cert.org/vuls/id/600724
- https://github.com/advisories/GHSA-wx3r-f6q6-jhjw
- https://www.cve.org/CVERecord?id=CVE-2014-2321
- https://community.rapid7.com/community/infosec/blog/2014/03/03/disclosure-r7-2013-18-zte-f460-and-zte-f660-webshellcmdgch-backdoor
---

# china-telecom-f460-gateway-rce: 电信天翼网关 F460 web_shell_cmd.gch 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HQU9pwFukr_VXgiIkWkYShx8WbdByXbrZAZF-R7LBNnjVsQnLQkWDPxaHoueIhxkJ6CU7tPRmrqZX-K-e_bJs6o5AlDXkj86NkFK9WfK7x87s5kQZ8GSqBqzthpT_OuvX3p_NV0NtGnEEh6cX91sb7QCzkF_uGcxppIaZog) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：China Telecom F460 Gateway
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

2014 年 3 月 3 日，Rapid7 团队发布了中兴 F460 / F660 后门信息[1]，任何可以访问设备的用户都可以直接访问一个命令执行的 Web 界面，并以 root 权限执行任意命令。经过验证，此漏洞不止存在于 Rapid7 公开的两个型号（ F460 / F660 ）的设备中，其他型号也存在此问题（主要有 F412、F420、F460、F660、ZXA10F460 等）。且描述中的两个型号也不一定存在此漏洞，可能与电信装机时的配置有关fofa: title="F460"

## PoC

```yaml
id: china-telecom-f460-gateway-rce

info:
  name: 电信天翼网关 F460 web_shell_cmd.gch 远程命令执行漏洞
  author: jijue
  severity: critical
  verified: true
  description: |-
    2014 年 3 月 3 日，Rapid7 团队发布了中兴 F460 / F660 后门信息[1]，
    任何可以访问设备的用户都可以直接访问一个命令执行的 Web 界面，并以 root 权限执行任意命令。
    经过验证，此漏洞不止存在于 Rapid7 公开的两个型号（ F460 / F660 ）的设备中，
    其他型号也存在此问题（主要有 F412、F420、F460、F660、ZXA10F460 等）。
    且描述中的两个型号也不一定存在此漏洞，可能与电信装机时的配置有关
    fofa: title="F460"
  tags: telecom,f460,rce
  created: 2023/05/26

rules:
  r0:
    request:
      method: GET
      path: /web_shell_cmd.gch
    expression: response.status == 200 && response.body.bcontains(b'please input shell command:')
expression: r0()
```

独立文件：[`pocs/2025/2025_china-telecom-f460-gateway-rce-电信天翼网关-f460-web-shell-cmd-gch-远程命令执行漏洞.yaml`](../../pocs/2025/2025_china-telecom-f460-gateway-rce-电信天翼网关-f460-web-shell-cmd-gch-远程命令执行漏洞.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/china-telecom-f460-gateway-rce.yaml
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E7%94%B5%E4%BF%A1-%E5%A4%A9%E7%BF%BC%E7%BD%91%E5%85%B3F460-web_shell_cmd.gch-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.hackjie.com/docs/3239.html
- https://www.ddpoc.com/DVB-2021-2576.html
- https://nvd.nist.gov/vuln/detail/cve-2014-2321
- https://www.tenable.com/plugins/nessus/73104
- https://www.kb.cert.org/vuls/id/600724
- https://github.com/advisories/GHSA-wx3r-f6q6-jhjw
- https://www.cve.org/CVERecord?id=CVE-2014-2321
- https://community.rapid7.com/community/infosec/blog/2014/03/03/disclosure-r7-2013-18-zte-f460-and-zte-f660-webshellcmdgch-backdoor
